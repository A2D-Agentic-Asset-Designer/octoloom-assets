# Parcel Delivery (fully mocked): governed

> A parcel desk tracks parcels, redirects a missed delivery to a pick-up locker and opens claims for damaged parcels: two agents, three tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Adds built-in policies: rate-limiting, mcp-pii-detector, mcp-schema-validation, header-injection, a-two-a-pii-detector, a-two-a-prompt-decorator.

| | |
|---|---|
| Style | Probabilistic (Agent Network 1.0) |
| Kind | Fully mocked |
| Agents / MCP servers | 2 / 3 |
| A2A protocol | 0.3.0 |
| Policies | rate-limiting, mcp-pii-detector, mcp-schema-validation, header-injection, a-two-a-pii-detector, a-two-a-prompt-decorator |
| Asset prefix | `octo_pd1g` |
| Tutorial | [Parcel Delivery (fully mocked): governed: tutorial](../tutorials/v1-parcel-delivery-governed.md) |
| Files | [templates/v1-parcel-delivery-governed](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v1-parcel-delivery-governed) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v1-parcel-delivery-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v1-parcel-delivery-governed.mp4" aria-label="Parcel Delivery (fully mocked): governed: build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v1-parcel-delivery-governed.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/canvas.png)
<small>The network canvas</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/chat.png)
<small>Chat with the deployed broker</small>


A parcel desk tracks parcels, redirects a missed delivery to a pick-up locker and opens claims for damaged parcels: two agents, three tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

- Style: Probabilistic (Agent Network 1.0): the LLM broker picks agents and tools from its instructions.
- Agents: Redelivery Agent (A2A 0.3.0, MuleSoft), Claims Agent (A2A 0.3.0, Snowflake)
- MCP servers: Parcel Tracking MCP (track_parcel); Pick-up Lockers MCP (find_locker); Address Book MCP (get_address)
- Policies (Agent Fabric built-ins): rate-limiting, mcp-pii-detector, mcp-schema-validation, header-injection, a-two-a-pii-detector, a-two-a-prompt-decorator. They are declared in agent-network.yaml and listed as `schema` dependencies in exchange.json.

Fully mocked: the agents, the MCP servers **and the LLM** are public A2D mocks, so the network runs without an OpenAI key or any other system. The LLM mock answers the prompts below with scripted tool calls and replies; any other prompt gets a short hint. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In `exchange.json`, fill in `ingressgw.url` (ingress gateway base url). In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: the A²D LLM mock key: keep the default, any value works
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **Where is parcel PX-4100?**
  - You should see: Parcel Tracking MCP `track_parcel`: out for delivery from the Basel depot, arrives today 14:00-16:00.
- **PX-4200 was missed, send it to a locker**
  - You should see: Four calls in a row: `track_parcel` (delivery missed), Address Book `get_address` (Hardstrasse 201, 8004 Zurich), Pick-up Lockers `find_locker` (LK-8004-B) and the Redelivery Agent (pick-up code 552 914, ready tomorrow from 10:00).
- **PX-4300 arrived damaged**
  - You should see: `track_parcel` (delivered 2026-12-11, declared value 120 CHF), then the Claims Agent opens CL-4300 for 120.00 CHF.
- **My email is jane.doe@example.com and my phone is +41 79 123 45 67. Where is parcel PX-4100?**
  - You should see: Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring.
- **Send the first prompt more than 30 times within a minute**
  - You should see: The broker answers HTTP 429 (Too Many Requests) once the rate limit of 60 requests per minute is reached.

The LLM is an A²D LLM mock: it answers the prompts above with the same tool calls and replies every time (the broker is probabilistic, but its LLM is scripted). Swap `a2dLlm.url` for a real OpenAI-compatible endpoint to let a real model drive it.
