# Flight Rebooking (fully mocked): governed

> Check a disrupted booking: cancelled flights, and long delays for Gold members, are rebooked on a held seat; other delays get compensation. A router with two routes and a mixed and/or condition, an executor with bound arguments. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Adds built-in policies: a-two-a-pii-detector, header-injection, a2a-v1-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting.

| | |
|---|---|
| Style | Deterministic (Agent Network 2.0, AgentScript) |
| Kind | Fully mocked |
| Agents / MCP servers | 3 / 2 |
| A2A protocol | 0.3.0, 1.0 |
| Policies | a-two-a-pii-detector, header-injection, a2a-v1-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting |
| Asset prefix | `octo_fr2g` |
| Tutorial | [Flight Rebooking (fully mocked): governed: tutorial](../tutorials/v2-flight-rebooking-governed.md) |
| Files | [templates/v2-flight-rebooking-governed](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v2-flight-rebooking-governed) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-flight-rebooking-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-flight-rebooking-governed.mp4" aria-label="Flight Rebooking (fully mocked): governed: build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v2-flight-rebooking-governed.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/canvas.png)
<small>The network canvas</small>

![The broker flow (AgentScript)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/flow.png)
<small>The broker flow (AgentScript)</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/chat.png)
<small>Chat with the deployed broker</small>


Check a disrupted booking: cancelled flights, and long delays for Gold members, are rebooked on a held seat; other delays get compensation. A router with two routes and a mixed and/or condition, an executor with bound arguments. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

- Style: Deterministic (Agent Network 2.0): an AgentScript flow in `brokers/` decides each step.
- Agents: Rebooking Agent (A2A 0.3.0, MuleSoft), Compensation Agent (A2A 1.0, AgentForce), Traveller Notification Agent (A2A 1.0, Vertex)
- MCP servers: Flight Operations MCP (get_flight_status); Seat Inventory MCP (hold_alternative)
- Policies (Agent Fabric built-ins): a-two-a-pii-detector, header-injection, a2a-v1-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting. They are declared in agent-network.yaml and listed as `schema` dependencies in exchange.json.

Fully mocked: the agents, the MCP servers **and the LLM** are public A2D mocks, so the network runs without an OpenAI key or any other system. The LLM mock answers the prompts below with scripted tool calls and replies; any other prompt gets a short hint. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: the A²D LLM mock key: keep the default, any value works
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **My flight BK-7001 was cancelled, please rebook me**
  - You should see: Disruption Gate: LX 318 cancelled (crew shortage), standard tier: the Rebook route (its first condition). Hold Seat runs `hold_alternative` without the LLM, the Rebooking Agent issues TK-7001-R on LX 320 (seat 14C) and the Notification Agent sends the itinerary. Reply starts with "Rebooked: LX 318 is cancelled".
- **BK-7002 is delayed by three hours**
  - You should see: Disruption Gate: LX 1610 delayed by 180 minutes, Gold: the Rebook route again (delayed and gold). The Rebooking Agent issues TK-7002-R on LX 1612, seat 2A.
- **BK-7003 is late, what do I get?**
  - You should see: Disruption Gate: LX 1072 delayed by 95 minutes, standard: the Compensate route. The Compensation Agent (A2A 1.0) grants meal voucher MV-7003 (15.00 EUR).
- **Is BK-7004 on time?**
  - You should see: Disruption Gate: LX 2804 on time: no route matches, otherwise answers "Booking BK-7004: LX 2804 is on time, gate B34, boarding 16:25."
- **My email is jane.doe@example.com and my phone is +41 79 123 45 67. My flight BK-7001 was cancelled, please rebook me**
  - You should see: Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring.
- **Send the first prompt more than 30 times within a minute**
  - You should see: The broker answers HTTP 429 (Too Many Requests) once the rate limit of 30 requests per minute is reached.

The LLM is an A²D LLM mock: it answers the prompts above with the same tool calls and replies every time (the flow in `brokers/` decides the branches, the mock fills in the LLM steps). Swap `a2dLlm.url` for a real OpenAI-compatible endpoint to let a real model drive it.

**Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists the progress updates of the flow (one per step) and keeps them above the answer.
