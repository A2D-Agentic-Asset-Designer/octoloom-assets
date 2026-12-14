# Customer Service Broker: governed

> One front door for orders, returns, billing and loyalty questions, backed by a CRM tool server. Adds built-in policies: rate-limiting, mcp-pii-detector, a-two-a-pii-detector, header-injection, a-two-a-prompt-decorator.

| | |
|---|---|
| Style | Probabilistic (Agent Network 1.0) |
| Kind | Governed |
| Agents / MCP servers | 4 / 1 |
| A2A protocol | 0.3.0 |
| Policies | rate-limiting, mcp-pii-detector, a-two-a-pii-detector, header-injection, a-two-a-prompt-decorator |
| Asset prefix | `octo_cs1g` |
| Tutorial | [Customer Service Broker: governed: tutorial](../tutorials/v1-customer-service-governed.md) |
| Files | [templates/v1-customer-service-governed](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v1-customer-service-governed) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v1-customer-service-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v1-customer-service-governed.mp4" aria-label="Customer Service Broker: governed: build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v1-customer-service-governed.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-customer-service-governed/img/canvas.png)
<small>The network canvas</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-customer-service-governed/img/chat.png)
<small>Chat with the deployed broker</small>


One front door for orders, returns, billing and loyalty questions, backed by a CRM tool server.

- Style: Probabilistic (Agent Network 1.0): the LLM broker picks agents and tools from its instructions.
- Agents: Order Status Agent (A2A 0.3.0, MuleSoft), Returns Agent (A2A 0.3.0, AgentForce), Billing Agent (A2A 0.3.0, Bedrock), Loyalty Agent (A2A 0.3.0, Vertex)
- MCP servers: CRM MCP (get_customer, create_case, list_cases)
- Policies (Agent Fabric built-ins): rate-limiting, mcp-pii-detector, a-two-a-pii-detector, header-injection, a-two-a-prompt-decorator. They are declared in agent-network.yaml and listed as `schema` dependencies in exchange.json.

All agents and MCP servers are public A2D mocks, so the network runs without any other system. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In `exchange.json`, fill in `ingressgw.url` (ingress gateway base url). In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `openai.apiKey`: your OpenAI API key (required)
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **Where is order SO-9001 for customer C-2001?**
  - You should see: CRM `get_customer` finds Lena Fischer (Gold). Order Status Agent: SO-9001 shipped with DHL, ETA 2026-11-12.
- **I am C-2001. I want to return the shoes from order SO-9002**
  - You should see: Order Status Agent: SO-9002 is delivered. Returns Agent opens return RMA-4410.
- **Why was I charged twice on invoice INV-7781? I am C-2001**
  - You should see: Billing Agent: invoice INV-7781 has one charge and one pre-authorisation, released within 3 days. The broker may log CRM case CS-30551 with `create_case`.
- **How many points do I have? I am C-2001. Redeem them for a voucher**
  - You should see: Loyalty Agent: 1,840 points, Gold tier until 2027-03-31. Redeeming 500 points gives voucher VC-5050 (10 EUR), 1,340 points left.
- **I am C-2001. Exchange the shoes from SO-9002 for a bigger size**
  - You should see: Returns Agent: exchange EX-118, size 42 replaces size 41.
- **My email is jane.doe@example.com and my phone is +41 79 123 45 67. Where is order SO-9001 for customer C-2001?**
  - You should see: Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring.
- **Send the first prompt more than 30 times within a minute**
  - You should see: The broker answers HTTP 429 (Too Many Requests) once the rate limit of 60 requests per minute is reached.

The broker is probabilistic: the LLM picks the agents and tools, so the wording and the order of the calls can change between runs. The ids and numbers come from the mocks and stay the same.
