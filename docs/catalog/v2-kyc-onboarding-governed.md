# KYC / AML Onboarding: governed

> New banking customers are screened (document, sanctions, risk score); low risk opens the account, medium goes to an analyst, high opens a compliance case. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

| | |
|---|---|
| Style | Deterministic (Agent Network 2.0, AgentScript) |
| Kind | Governed |
| Agents / MCP servers | 2 / 3 |
| A2A protocol | 1.0, 0.3.0 |
| Policies | a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting |
| Asset prefix | `octo_ko2g` |
| Tutorial | [KYC / AML Onboarding: governed: tutorial](../tutorials/v2-kyc-onboarding-governed.md) |
| Files | [templates/v2-kyc-onboarding-governed](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v2-kyc-onboarding-governed) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v2-kyc-onboarding-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v2-kyc-onboarding-governed.mp4" aria-label="KYC / AML Onboarding: governed: build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v2-kyc-onboarding-governed.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding-governed/img/canvas.png)
<small>The network canvas</small>

![The broker flow (AgentScript)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding-governed/img/flow.png)
<small>The broker flow (AgentScript)</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding-governed/img/chat.png)
<small>Chat with the deployed broker</small>


New banking customers are screened (document, sanctions, risk score); low risk opens the account, medium goes to an analyst, high opens a compliance case.

- Style: Deterministic (Agent Network 2.0): an AgentScript flow in `brokers/` decides each step.
- Agents: KYC Analyst Agent (A2A 1.0, Azure), Account Opening Agent (A2A 0.3.0, AgentForce)
- MCP servers: Identity Verification MCP (verify_document); Sanctions Screening MCP (screen_name); Customer Risk MCP (score_customer, open_case)
- Policies (Agent Fabric built-ins): a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting. They are declared in agent-network.yaml and listed as `schema` dependencies in exchange.json.

All agents and MCP servers are public A2D mocks, so the network runs without any other system. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `openai.apiKey`: your OpenAI API key (required)
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **Onboard applicant AP-7001, Lena Novak, from Austria**
  - You should see: Identity `verify_document`, Sanctions `screen_name`: no hit, Risk `score_customer`: low (12). Account Opening opens CH93-0000-7001.
- **Onboard applicant AP-7002 from Germany**
  - You should see: Risk medium (48): the KYC Analyst confirms the source of funds, and Account Opening opens CH93-0000-7002 with enhanced monitoring.
- **Onboard applicant AP-7003, Victor Example, from Panama**
  - You should see: Sanctions hit (0.93), risk high (91): Risk `open_case` opens CMP-2026-0419. No account.
- **Onboard applicant AP-9999**
  - You should see: No document on file, so the risk band is medium and the KYC Analyst asks for more proof; no account is opened.
- **My email is jane.doe@example.com and my phone is +41 79 123 45 67. Onboard applicant AP-7001, Lena Novak, from Austria**
  - You should see: Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring.
- **Send the first prompt more than 30 times within a minute**
  - You should see: The broker answers HTTP 429 (Too Many Requests) once the rate limit of 30 requests per minute is reached.

The broker is deterministic: the branches are fixed in the flow in `brokers/` (open the `.agent` file to see them). The LLM only reads the ids from your prompt and writes the reply text, so the same input takes the same branch.

**Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists the progress updates of the flow (one per step) and keeps them above the answer.
