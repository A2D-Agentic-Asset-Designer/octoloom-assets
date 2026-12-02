# Insurance Claims (FNOL to Payout)

> Classify a claim, check coverage, gate on fraud risk, then settle through adjuster and payment agents.

| | |
|---|---|
| Style | Deterministic (Agent Network 2.0, AgentScript) |
| Kind | Use case |
| Agents / MCP servers | 4 / 2 |
| A2A protocol | 1.0, 0.3.0 |
| Policies | none |
| Asset prefix | `octo_ic2` |
| Tutorial | [Insurance Claims (FNOL to Payout): tutorial](../tutorials/v2-insurance-claims.md) |
| Files | [templates/v2-insurance-claims](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v2-insurance-claims) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v2-insurance-claims.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v2-insurance-claims.mp4" aria-label="Insurance Claims (FNOL to Payout): build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v2-insurance-claims.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-insurance-claims/img/canvas.png)
<small>The network canvas</small>

![The broker flow (AgentScript)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-insurance-claims/img/flow.png)
<small>The broker flow (AgentScript)</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-insurance-claims/img/chat.png)
<small>Chat with the deployed broker</small>


Classify a claim, check coverage, gate on fraud risk, then settle through adjuster and payment agents.

- Style: Deterministic (Agent Network 2.0): an AgentScript flow in `brokers/` decides each step.
- Agents: FNOL Intake Agent (A2A 1.0, AgentForce), Fraud Screening Agent (A2A 0.3.0, Databricks), Claims Adjuster Agent (A2A 1.0, MuleSoft), Claims Payments Agent (A2A 0.3.0, Bedrock)
- MCP servers: Policy Admin MCP (check_coverage); Claims MCP (create_claim, refer_to_siu)

All agents and MCP servers are public A2D mocks, so the network runs without any other system. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `openai.apiKey`: your OpenAI API key (required)
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **My car was hit in a parking lot, policy POL-5001**
  - You should see: FNOL takes the claim, Policy Admin `check_coverage` confirms motor cover, Claims `create_claim`, creates CLM-30017, Fraud: low (12), Adjuster proposes 1,980 CHF (2,480 minus 500 deductible) and Payments releases PAY-77120.
- **Water damage in the kitchen, policy POL-5002, about 18,000 CHF**
  - You should see: Fraud risk high (82): new policy and amount above 10,000 CHF. Claims `refer_to_siu` opens SIU-0091 (investigator R. Meier). No payment.
- **Storm damage on my roof, policy POL-5003**
  - You should see: Policy Admin: the policy lapsed. The flow ends in the not-covered branch.

The broker is deterministic: the branches are fixed in the flow in `brokers/` (open the `.agent` file to see them). The LLM only reads the ids from your prompt and writes the reply text, so the same input takes the same branch.

**Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists the progress updates of the flow (one per step) and keeps them above the answer.
