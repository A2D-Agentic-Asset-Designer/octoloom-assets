# Card Dispute (fully mocked): secured

> Dispute a card payment: unknown payments block the card and open a fraud case in one step (an MCP tool and an agent), small or premium wrong-amount payments get an instant credit without the LLM, the others go to the merchant. Two agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM on the A²D LLM mock, outbound message logging.

| | |
|---|---|
| Style | Deterministic (Agent Network 2.0, AgentScript) |
| Kind | Fully mocked |
| Agents / MCP servers | 2 / 2 |
| A2A protocol | 0.3.0, 1.0 |
| Policies | message-logging-outbound, rate-limiting |
| Asset prefix | `octo_cd2s` |
| Tutorial | [Card Dispute (fully mocked): secured: tutorial](../tutorials/v2-card-dispute-secured.md) |
| Files | [templates/v2-card-dispute-secured](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v2-card-dispute-secured) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-card-dispute-secured.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-card-dispute-secured.mp4" aria-label="Card Dispute (fully mocked): secured: build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v2-card-dispute-secured.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/canvas.png)
<small>The network canvas</small>

![The broker flow (AgentScript)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/flow.png)
<small>The broker flow (AgentScript)</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/chat.png)
<small>Chat with the deployed broker</small>


Dispute a card payment: unknown payments block the card and open a fraud case in one step (an MCP tool and an agent), small or premium wrong-amount payments get an instant credit without the LLM, the others go to the merchant. Two agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

- Style: Deterministic (Agent Network 2.0): an AgentScript flow in `brokers/` decides each step.
- Agents: Fraud Agent (A2A 0.3.0, MuleSoft), Merchant Disputes Agent (A2A 1.0, AgentForce)
- MCP servers: Card Transactions MCP (get_transaction); Card Services MCP (block_card, issue_credit)
- Secured: every agent and MCP connection authenticates (Basic or Client ID enforcement, alternating). User names and client ids are variables, passwords and client secrets are secret variables asked for at deploy time. The LLM stays on the A²D LLM mock (`a2dLlm.url`). Upstream calls are logged with the outbound Message Logging policy. Policies: message-logging-outbound, rate-limiting.

Fully mocked: the agents, the MCP servers **and the LLM** are public A2D mocks, so the network runs without an OpenAI key or any other system. The LLM mock answers the prompts below with scripted tool calls and replies; any other prompt gets a short hint. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: the A²D LLM mock key: keep the default, any value works
   - `fraudAgent.password`: Password (any value works with the A²D mocks)
   - `merchantAgent.clientSecret`: Client secret (any value works with the A²D mocks)
   - `transactionsMcp.clientSecret`: Client secret (any value works with the A²D mocks)
   - `cardsMcp.password`: Password (any value works with the A²D mocks)
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **I don't recognise transaction TX-9001**
  - You should see: Transaction Gate: 249.00 EUR at GAMESTREAM*ONLINE. The Fraud route: Secure Card calls `block_card` (card ending 4421, replacement RC-4421) and then the Fraud Agent (case FR-9001) in one step.
- **TX-9002 charged me the wrong amount**
  - You should see: Transaction Gate: small amount (24.80 EUR instead of 12.40 EUR at Cafe Lumen): the Instant credit route. Instant Credit runs `issue_credit` without the LLM; reply starts with "Instant credit for TX-9002".
- **Wrong amount on TX-9003, I paid twice the fare**
  - You should see: Transaction Gate: large amount, premium customer: Instant credit again (premium and wrong amount): charged 960 EUR instead of 480 EUR at Alpine Rail, the difference back within 1 working day.
- **My order TX-9004 never arrived**
  - You should see: Transaction Gate: 1180 EUR at Nordic Home Store, standard: no route matches, otherwise the Merchant Disputes Agent (A2A 1.0) raises MD-9004.
- **I don't recognise transaction TX-9001**
  - You should see: Same answer as the plain variant: the A²D mocks accept any credentials. The Tracer shows each authenticated upstream call, and the outbound Message Logging policy writes one log line per call.

The LLM is an A²D LLM mock: it answers the prompts above with the same tool calls and replies every time (the flow in `brokers/` decides the branches, the mock fills in the LLM steps). Swap `a2dLlm.url` for a real OpenAI-compatible endpoint to let a real model drive it.

**Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists the progress updates of the flow (one per step) and keeps them above the answer.
