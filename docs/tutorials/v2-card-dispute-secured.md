# Tutorial: Card Dispute (fully mocked): secured

[All tutorials](index.md) · [Getting started](../getting-started.md) · Deterministic network (Agent Network 2.0, AgentScript) · Technical · fully mocked · secured

> Dispute a card payment: unknown payments block the card and open a fraud case in one step (an MCP tool and an agent), small or premium wrong-amount payments get an instant credit without the LLM, the others go to the merchant. Two agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM on the A²D LLM mock, outbound message logging.

| Agents | MCP servers | A2A | Policies | Template id |
|---|---|---|---|---|
| 2 | 2 | 0.3.0, 1.0 | 2 | `v2-card-dispute-secured` |

There are three ways to use this template:

1. **[Just use it](#path-1-just-use-it)**: create the project, deploy it and chat with it in about 10 minutes.
2. **[Learn step by step](#path-2-learn-step-by-step)**: the same steps, with what each part of the network does and how Octoloom shows it.
3. **[Build it from scratch](#path-3-build-it-from-scratch)**: start from a blank project and build the same network yourself, no code, one screenshot per step.

## Before you start

- VS Code with **Octoloom for Agent Fabric** installed (Marketplace), version 0.9.27 or later.
- An Anypoint organization with Agent Fabric, an environment, a [Small Managed Omni Gateway](../start/gateway.md) and a [connected app](../start/connected-app.md) (client ID and secret). New to Anypoint? **[Before you start](../start/index.md)** shows the trial account, the gateway, the connected app and connecting Octoloom, step by step with videos.
- No OpenAI key: the LLM is an A²D LLM mock as well (`a2dLlm.url`), with scripted answers for the Try it prompts.
- Nothing else: all agents, MCP servers and the LLM are public A²D mocks, so the network runs without any other system or key.

## Path 1: Just use it

1. **Home → Start → New Deterministic Network.** In the dialog pick **Technical**, then the card **Card Dispute (fully mocked): secured**. Choose a folder and click **Create**.
2. **Deploy.** In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: A2D LLM mock key (any value works)
   - `fraudAgent.password`: Password (secret, entered at deploy time)
   - `merchantAgent.clientSecret`: Client secret (secret, entered at deploy time)
   - `transactionsMcp.clientSecret`: Client secret (secret, entered at deploy time)
   - `cardsMcp.password`: Password (secret, entered at deploy time)
3. **Chat.** When the status light is green, click **Open chat** and paste:
   - `I don't recognise transaction TX-9001`
   - `TX-9002 charged me the wrong amount`
   - `Wrong amount on TX-9003, I paid twice the fare`
   - `My order TX-9004 never arrived`
   - `I don't recognise transaction TX-9001`

Done. The rest of this page explains what you just ran.

## Path 2: Learn step by step

### Step 1. Connect Octoloom

Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. A²D isn't needed: the mock URLs are already the defaults in `exchange.json`. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin. Use **Install** or **Repair** on any red row.

### Step 2. Create the project from the template

On **Home**, click **New Deterministic Network**. In **2 Start from**, choose **Technical** and click **Card Dispute (fully mocked): secured**. The right side shows the template README: what it contains, **Deploy in 3 steps** and **Try it**. Keep the suggested name `card-dispute-secured` or type your own, pick the folder and click **Create**.

![New Project dialog with Card Dispute (fully mocked): secured selected](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/new-project.png)

Octoloom writes `agent-network.yaml`, `exchange.json`, `README.md` and the broker flow in `brokers/`, and opens the canvas. Every id gets the template prefix `octo_cd2s_`, so several templates can be deployed into one org side by side.

### Step 3. Read the network on the canvas

![Card Dispute (fully mocked): secured on the Deterministic network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/canvas.png)

Each card is a part of `agent-network.yaml`. Click one to open it in the inspector on the right. Each change in the inspector is a change to the text, so the YAML stays the source of truth (**Code** view shows it).

- **Broker Dispute Broker** (`octo_cd2s_dispute_broker`): its AgentScript flow decides every step.
- **Agent Fraud Agent**: Opens fraud cases and orders replacement cards.
- **Agent Merchant Disputes Agent**: Raises disputes with the merchant.
- **MCP server Card Transactions MCP**: Card payments and customer segment. Tools: `get_transaction`.
- **MCP server Card Services MCP**: Blocks cards and books credits. Tools: `block_card`, `issue_credit`.

Try this on the canvas: use the zoom bar and the minimap, drag a card, or **Auto layout**. The layout is saved per file. **Minimize all** turns the cards into icon tiles. Click a connection line to see which broker uses which agent or tool.

### Step 4. Follow the broker flow (AgentScript)

Double-click the broker card (or open `brokers/dispute-broker.agent`). The flow editor shows the AgentScript program that decides every step. The LLM only extracts fields and writes text, so the same input always takes the same branch.

![Card Dispute (fully mocked): secured broker flow](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/flow.png)

| Step | Kind | What it does |
|---|---|---|
| `disputeBrokerTrigger` | Trigger | Starts the flow when an A2A message arrives at the broker. |
| `extractDispute` | Generator | Extracts the transaction id and the dispute reason. |
| `transactionGate` | Subagent | Reads the payment with the Card Transactions MCP. |
| `disputeRouter` | Router | Unknown payments are treated as fraud; small or premium wrong amounts get an instant credit; the rest goes to the merchant. |
| `secureCard` | Subagent | Blocks the card with the Card Services MCP, then opens a fraud case through the Fraud agent. |
| `secured` | Echo | Ends the flow with the `secured` reply. |
| `instantCredit` | Executor | Books an instant credit. |
| `credited` | Echo | Ends the flow with the `credited` reply. |
| `contactMerchant` | Subagent | Raises the dispute with the merchant. |
| `disputed` | Echo | Ends the flow with the `disputed` reply. |
| `progressExtractDispute` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressTransactionGate` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressSecureCard` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressInstantCredit` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressContactMerchant` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |

Click a step to edit it in the inspector. **+ Step** adds a node, and **+ Step → Patterns** inserts whole shapes such as retry, human in the loop or a guardrail check. **Code** shows the `.agent` text with completion.

### Step 5. See the secured connections

This variant adds Agent Fabric policies. Open a broker or connection and look at its **Policies** section. Each policy folds open to show its configuration:
- `message-logging-outbound`
- `rate-limiting`

Secured: every agent and MCP connection authenticates (Basic or Client ID enforcement, alternating). User names and client ids are variables, passwords and client secrets are secret variables asked for at deploy time. The LLM stays on the A²D LLM mock (`a2dLlm.url`). Upstream calls are logged with the outbound Message Logging policy. Policies: message-logging-outbound, rate-limiting.

Open a connection card. Its **Authentication** section shows the kind (Basic, Client ID enforcement and so on). Names and client IDs are normal variables; passwords and secrets are **secret variables** that Octoloom asks for at deploy time and never stores.

Run **Governance** (shield icon in the canvas toolbar) to check the project against the Agent Fabric rulesets. It runs locally, and findings show on the cards with **Fix** where one exists.

### Step 6. Validate and build

In the canvas toolbar, open the CLI menu: **Validate** does a dry run of build, publish and deploy and lists problems in the Problems panel (click one to jump to the card). **Build** repairs and packages the project locally with anypoint-cli-v4.

The variables of this template (in `exchange.json`, open it for the no-code form):

| Variable | What | Default |
|---|---|---|
| `a2dLlm.url` | A2D LLM mock base URL (OpenAI-compatible) | `https://www.a2d-ai.com/api/platform/8a8bf8f5-5de4-4173-9f1a-d413b35e7758/llm/v1` |
| `fraudAgent.url` | Fraud Agent (A2D mock, A2A 0.3.0) URL | `https://www.a2d-ai.com/api/platform/b7da7192-b7d7-4bd4-82e4-5cb10151f28c/a2a` |
| `fraudAgent.username` | User name for Basic authentication | `octoloom-demo` |
| `merchantAgent.url` | Merchant Disputes Agent (A2D mock, A2A 1.0) URL | `https://www.a2d-ai.com/api/platform/cfef1d14-64be-4ebe-8335-73716e631fc4/a2a` |
| `merchantAgent.clientId` | Client ID for Client ID Enforcement | `octoloom-demo-client` |
| `transactionsMcp.url` | Card Transactions MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/6fe2f4a7-98e9-46e3-9ca7-02ec3e2cb4ae/` |
| `transactionsMcp.clientId` | Client ID for Client ID Enforcement | `octoloom-demo-client` |
| `cardsMcp.url` | Card Services MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/4bc33520-8bbb-4b30-84d7-aa20ba819682/` |
| `cardsMcp.username` | User name for Basic authentication | `octoloom-demo` |

### Step 7. Deploy

Open **Projects & Deploy** and click **Deploy** on the project (or **Deploy…** on the canvas). Pick your gateway (the chips show its status and space), keep **Tracing**, **Wait until the network is ready** and **Publish before deploy** on, then enter the secrets. Nothing you type is stored:

- `a2dLlm.apiKey`: A2D LLM mock key (any value works)
- `fraudAgent.password`: Password (secret, entered at deploy time)
- `merchantAgent.clientSecret`: Client secret (secret, entered at deploy time)
- `transactionsMcp.clientSecret`: Client secret (secret, entered at deploy time)
- `cardsMcp.password`: Password (secret, entered at deploy time)

The square status light goes from blue (deploying) to green (**Deployed and running**). The deployment box lists every broker URL; click one to copy it.

### Step 8. Chat with the broker

Click **Open chat** on the deployment box. On the left is the network (the cards light up as they are called), and on the right is the conversation with its task states. **Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists its progress updates (*Extracting the transaction id and the dispute reason...*, *Reading the payment with the Card Transactions MCP...*) and keeps them above the answer. Paste the prompts one at a time:

![Card Dispute (fully mocked): secured in the broker chat](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/chat.png)

*The LLM is a scripted A²D LLM mock, so the broker gives the same answer every time; the ids in the table are checked by a live deploy.*

| Prompt | You should see |
|---|---|
| `I don't recognise transaction TX-9001` | Transaction Gate: 249.00 EUR at GAMESTREAM*ONLINE. The Fraud route: Secure Card calls `block_card` (card ending 4421, replacement RC-4421) and then the Fraud Agent (case FR-9001) in one step. |
| `TX-9002 charged me the wrong amount` | Transaction Gate: small amount (24.80 EUR instead of 12.40 EUR at Cafe Lumen): the Instant credit route. Instant Credit runs `issue_credit` without the LLM; reply starts with "Instant credit for TX-9002". |
| `Wrong amount on TX-9003, I paid twice the fare` | Transaction Gate: large amount, premium customer: Instant credit again (premium and wrong amount): charged 960 EUR instead of 480 EUR at Alpine Rail, the difference back within 1 working day. |
| `My order TX-9004 never arrived` | Transaction Gate: 1180 EUR at Nordic Home Store, standard: no route matches, otherwise the Merchant Disputes Agent (A2A 1.0) raises MD-9004. |
| `I don't recognise transaction TX-9001` | Same answer as the plain variant: the A²D mocks accept any credentials. The Tracer shows each authenticated upstream call, and the outbound Message Logging policy writes one log line per call. |



### Step 9. Trace a reply

Under each reply, the **Tracer** icon opens the task in the **Agent Network Tracer**: a waterfall of every call the broker made (gateway, broker, LLM, A2A agents, MCP tools) on one time axis, coloured like the cards. Errors are red. Click a span to see its request and response. The **Network** view shows the same reply as a sequence of calls.

### Step 10. Share it (optional)

The **Share** icon in the chat header opens the Share dialog. **A²D sessions** invites people by email to chat with this deployed broker and brings their passed / failed marks and comments back. **Local portal** generates a small web chat you can run or host anywhere.

## Path 3: Build it from scratch

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-card-dispute-secured.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-card-dispute-secured.mp4" aria-label="Card Dispute (fully mocked): secured: build it from scratch" style="width:100%;border-radius:8px"></video>

Here you build the same network yourself, starting from a blank project. Every step uses a form, a menu or a button. You never import the template, and you never type YAML or AgentScript. The names below are the template's names without the `octo_cd2s_` prefix. You can use your own names, but keep them consistent.

> The text fields take plain values. Where a value looks like `${group.name}`, type it as shown: it is a **variable** that `exchange.json` declares and that deploy fills in.

### Step 3.1. Create a blank project with a starter broker

Connect Octoloom first, as in [Path 2, Step 1](#step-1-connect-octoloom). Then, on **Home**, click **New Deterministic Network**. In **2 Start from**, choose **Blank** and turn on **Add a starter broker**.

- **Broker name**: `Dispute Broker`
- **Name**: `card-dispute-secured-scratch` (the Exchange asset id; a different name from the template, so both can live in one org)
- **Parent folder**: pick a folder, then click **Create blank project**.

![Blank project with a starter broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-new.png)

The starter broker `dispute_broker` has an OpenAI LLM connection (`openai_connection`, MuleSoft's published OpenAI LLM) and a flow `brokers/dispute-broker.agent` with a trigger, one subagent and the built-in `done` reply. This template doesn't use OpenAI: the next step replaces that LLM with the A²D LLM mock.

### Step 3.2. Switch the LLM to the A²D LLM mock

This template needs no OpenAI key: its LLM is an **A²D LLM mock** with scripted answers. Open the **Asset Palette** (Octoloom side bar), pick the **A²D** tab and the **LLMs** filter, then drag **Octoloom Card Dispute: secured LLM** onto the broker card. The drop writes everything the LLM needs:

- the project LLM `a2d_octoloom_card_dispute_secured_llm` (`registry.llms`) and its connection `a2d_octoloom_card_dispute_secured_llm_connection` to the mock URL (no Exchange dependency);
- the variables `a2dOctoloomCardDisputeSecuredLlm.url` (the mock URL) and `a2dOctoloomCardDisputeSecuredLlm.apiKey` (the placeholder key `a2d-mock-key`, any value works) in `exchange.json`;
- the broker LLM: the flow's `default` model now targets `llm://a2d_octoloom_card_dispute_secured_llm_connection` with the model `gpt-5.6-terra`.

Keep these names: the rest of this tutorial uses them. Then remove the starter OpenAI LLM: select its card (**openai**, below the broker) and click **Remove from network** (trash icon) in the inspector. It removes the OpenAI connection and its `exchange.json` dependency. The Problems bar then shows **Variable openai.apiKey is declared in exchange.json but not used**: click **Remove it**.

![The A²D LLM mock on the broker after the drop](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-llm.png)

### Step 3.3. Add the agents

On the canvas, click **+** (Add to the network) → **Agent** → **Empty**. The new agent opens in the inspector on the right. Fill it in, then repeat for each agent:

![The Add to the network menu with the Agent submenu](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-add.png)

- **Fraud Agent**
  - **Identity → Key**: `fraud_agent`
  - **Info → Label**: Fraud Agent · **Description**: Opens fraud cases and orders replacement cards.
  - **Metadata → Platform**: `MuleSoft` (or click its icon under **Agent framework**)
  - **Interface**: keep `a2a_v03` (A2A 0.3.0). **Agent card (A2A 0.3)**: **Name** Fraud Agent, **Description** as above, **URL** `https://www.a2d-ai.com/api/platform/b7da7192-b7d7-4bd4-82e4-5cb10151f28c/a2a`
- **Merchant Disputes Agent**
  - **Identity → Key**: `merchant_agent`
  - **Info → Label**: Merchant Disputes Agent · **Description**: Raises disputes with the merchant.
  - **Metadata → Platform**: `AgentForce` (or click its icon under **Agent framework**)
  - **Interface**: click `a2a` (A2A 1.0). **Agent card (A2A 1.x)**: **Name** Merchant Disputes Agent, **Description** as above, **Supported interfaces → URL** `https://www.a2d-ai.com/api/platform/cfef1d14-64be-4ebe-8335-73716e631fc4/a2a`, Binding `JSONRPC`, Protocol version `1.0`

![An agent in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-agent.png)

The card skills are optional. Once the agent has a connection (two steps on), the inspector offers **Read skills from the live agent**, which fills them from the running agent.

### Step 3.4. Add the MCP servers

Click **+** → **MCP server** → **Empty**, then fill in:

- **Card Transactions MCP**: **Key** `transactions_mcp`, **Label** Card Transactions MCP, **Description** Card payments and customer segment · **Protocol version** `2025-06-18`. The transport is already Streamable HTTP on `/mcp`.
- **Card Services MCP**: **Key** `cards_mcp`, **Label** Card Services MCP, **Description** Blocks cards and books credits · **Protocol version** `2025-06-18`. The transport is already Streamable HTTP on `/mcp`.

### Step 3.5. Add the connections

A connection is the URL (and authentication) Agent Fabric uses to reach an agent or an MCP server. Click **+** → **Connection** → **Empty** once per agent and MCP server, and fill in:

| Key | Kind | Registry entry → Name | URL |
|---|---|---|---|
| `fraud_agent_connection` | `a2a` | `fraud_agent` | `${fraudAgent.url}` |
| `merchant_agent_connection` | `a2a` | `merchant_agent` | `${merchantAgent.url}` |
| `transactions_mcp_connection` | `mcp` | `transactions_mcp` | `${transactionsMcp.url}` |
| `cards_mcp_connection` | `mcp` | `cards_mcp` | `${cardsMcp.url}` |

![A connection in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-conn.png)

These connections also authenticate. In **Authentication**, pick the kind and type the values exactly as shown. The values are variables, and the secret ones are asked for at deploy time:

- `fraud_agent_connection`: **Basic (username / password)**, **username** `${fraudAgent.username}`, **password** `${fraudAgent.password}`
- `merchant_agent_connection`: **Client ID enforcement (client_id / client_secret headers)**, **clientId** `${merchantAgent.clientId}` (header `client_id`), **clientSecret** `${merchantAgent.clientSecret}` (header `client_secret`)
- `transactions_mcp_connection`: **Client ID enforcement (client_id / client_secret headers)**, **clientId** `${transactionsMcp.clientId}` (header `client_id`), **clientSecret** `${transactionsMcp.clientSecret}` (header `client_secret`)
- `cards_mcp_connection`: **Basic (username / password)**, **username** `${cardsMcp.username}`, **password** `${cardsMcp.password}`

### Step 3.6. Declare the variables

The Problems bar now shows **Variable ${…} is not declared in exchange.json** for each new variable. Click **Add to exchange.json** on each one.

Then open `exchange.json` (it opens as a form) and, under **Variables**, set the defaults:

| Variable | Default |
|---|---|
| `fraudAgent.url` | `https://www.a2d-ai.com/api/platform/b7da7192-b7d7-4bd4-82e4-5cb10151f28c/a2a` |
| `fraudAgent.username` | `octoloom-demo` |
| `merchantAgent.url` | `https://www.a2d-ai.com/api/platform/cfef1d14-64be-4ebe-8335-73716e631fc4/a2a` |
| `merchantAgent.clientId` | `octoloom-demo-client` |
| `transactionsMcp.url` | `https://www.a2d-ai.com/api/platform/6fe2f4a7-98e9-46e3-9ca7-02ec3e2cb4ae/` |
| `transactionsMcp.clientId` | `octoloom-demo-client` |
| `cardsMcp.url` | `https://www.a2d-ai.com/api/platform/4bc33520-8bbb-4b30-84d7-aa20ba819682/` |
| `cardsMcp.username` | `octoloom-demo` |
| `a2dOctoloomCardDisputeSecuredLlm.url` | `https://www.a2d-ai.com/api/platform/8a8bf8f5-5de4-4173-9f1a-d413b35e7758/llm/v1` |

Leave the secret variables (`fraudAgent.password`, `merchantAgent.clientSecret`, `transactionsMcp.clientSecret`, `cardsMcp.password`) empty: deploy asks for them and never stores them.
`a2dOctoloomCardDisputeSecuredLlm.apiKey` keeps its default `a2d-mock-key` from the drop: the mock accepts any key, so deploy needs no real one.

![The exchange.json form with the variables](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-vars.png)

Also click **Remove it** on any **declared but not used** variable that the Problems bar shows.

### Step 3.7. Declare the MCP tools

On each MCP server card, click the **Tools** row (or its pencil). Octoloom reads the tool list from the running server: tick the tools below. You can also type a name in **Add a tool by name…**.

- **Card Transactions MCP**: `get_transaction`
- **Card Services MCP**: `block_card`, `issue_credit`

![The Tools row of an MCP server card](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-tools.png)

### Step 3.8. Link the agents and MCP servers to the broker

Every agent and MCP card now has a **Broker** row with **Link to Dispute Broker**. Click it on each card. Octoloom adds the matching actions to the broker flow: one per agent and one per declared MCP tool.

![Link to the broker on the agent and MCP cards](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-link.png)

**Link to** also reads the required inputs from the tool schema. In the flow (next step), open **Connections** in the explorer and check that these actions show them under **Inputs** (one per line; type them if they are missing):
- `issue_credit`: `txn_id: string`, `reason: string`

### Step 3.9. Build the broker flow

On the broker card (or in its inspector), click **Open broker flow**. Then set up the flow:

1. **Settings → Language Settings**: on the `default` model, set **Reasoning effort (OpenAI)** to `LOW` (the mock ignores it; it keeps the flow ready for a real model, like the template).
2. **Settings → System Messages**: set the instructions to: *You are the card dispute desk of a bank. Block the card for unknown payments; credit small or premium wrong amounts at once; send the rest to the merchant.*
3. Select the `assistant` subagent and delete it (trash icon). The trigger and the built-in `done` reply stay.
4. Add the steps below in order. Select the step that comes before, click **Add node**, pick the kind and choose **Empty**, then set its **API name** in **General**. Octoloom wires each new step after the selected one, and you set the exact next step in the inspector.

![Add node in the flow editor](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-flow-add.png)

Select the trigger and, under **Go to**, pick `progressExtractDispute` once that step exists.

#### Generator `extractDispute`

- **Label** Extract Dispute · **Description** Extracts the transaction id and the dispute reason.
- **System instructions**:

  > Extract the transaction id (for example TX-9001) and the dispute reason from the message.
  > Use "UNKNOWN" when no transaction id is present.

- **Prompt**:

  > {!@request.payload.message.parts[0].text}

- **Structured output** (**Add field** for each):
  - `txn_id` (string): Transaction id, e.g. TX-9001, or UNKNOWN
  - `reason` (string): Why the payment is disputed · **Allowed values** `not_recognised`, `wrong_amount`, `not_received`
- **Next step (on exit) → Go to**: `progressTransactionGate`

#### Subagent `transactionGate`

- **Label** Transaction Gate · **Description** Reads the payment with the Card Transactions MCP.
- **System instructions**:

  > Call the transaction tool. amount_band is "small" below 50 EUR, else "large".
  > Copy the customer segment. Use only the allowed values.

- **Reasoning instructions**:

  > Transaction: {!@generator.extractDispute.output.txn_id}. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `get_transaction`
- **Limits → Max loops**: `3`
- **Structured output** (**Add field** for each):
  - `amount_band` (string): small below 50 EUR, else large · **Allowed values** `small`, `large`
  - `segment` (string): Customer segment from the tool · **Allowed values** `premium`, `standard`
  - `detail` (string): Amount and merchant from the tool
- **Next step (on exit) → Go to**: `disputeRouter`

#### Router `disputeRouter`

- **Description** Unknown payments are treated as fraud; small or premium wrong amounts get an instant credit; the rest goes to the merchant.
- **Routes** (**+**): **Label** Fraud · **When** `@generator.extractDispute.output.reason == "not_recognised"` · **Go to** `progressSecureCard`
- **Routes** (**+**): **Label** Instant credit · **When** `@subagent.transactionGate.output.amount_band == "small" or @subagent.transactionGate.output.segment == "premium" and @generator.extractDispute.output.reason == "wrong_amount"` · **Go to** `progressInstantCredit`
- **Otherwise → Go to**: `progressContactMerchant`

#### Subagent `secureCard`

- **Label** Secure Card · **Description** Blocks the card with the Card Services MCP, then opens a fraud case through the Fraud agent.
- **Reasoning instructions**:

  > First block the card of {!@generator.extractDispute.output.txn_id}, then open a fraud case for it ({!@subagent.transactionGate.output.detail}). Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `block_card`, `fraud_agent`
- **Limits → Max loops**: `4`
- **Next step (on exit) → Go to**: `secured`

#### Reply `secured`

- **Use expression**, then **Message (expression)**: `"Unknown payment (" + @subagent.transactionGate.output.detail + "). " + @subagent.secureCard.output`
- **Task state**: `TASK_STATE_COMPLETED`

#### Executor `instantCredit`

- **Description** Books an instant credit.
- **Steps (do)**: **Run action**
  - **Action** `issue_credit`
    - **Bind argument** `txn_id` = `@generator.extractDispute.output.txn_id`
    - **Bind argument** `reason` = `@generator.extractDispute.output.reason`
- **Next step (on exit) → Go to**: `credited`

#### Reply `credited`

- **Use expression**, then **Message (expression)**: `"Instant credit for " + @generator.extractDispute.output.txn_id + " (" + @subagent.transactionGate.output.detail + "): the difference is back on your card within 1 working day."`
- **Task state**: `TASK_STATE_COMPLETED`

#### Subagent `contactMerchant`

- **Label** Contact Merchant · **Description** Raises the dispute with the merchant.
- **Reasoning instructions**:

  > Raise a dispute for {!@generator.extractDispute.output.txn_id} ({!@generator.extractDispute.output.reason}): {!@subagent.transactionGate.output.detail}. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `merchant_agent`
- **Next step (on exit) → Go to**: `disputed`

#### Reply `disputed`

- **Use expression**, then **Message (expression)**: `"Dispute for " + @generator.extractDispute.output.txn_id + " (" + @subagent.transactionGate.output.detail + "). " + @subagent.contactMerchant.output`
- **Task state**: `TASK_STATE_COMPLETED`

#### Reply `progressExtractDispute`

- **Message text**: Extracting the transaction id and the dispute reason...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `extractDispute`

#### Reply `progressTransactionGate`

- **Message text**: Reading the payment with the Card Transactions MCP...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `transactionGate`

#### Reply `progressSecureCard`

- **Message text**: Blocking the card with the Card Services MCP, then opens a fraud case through the Fraud agent...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `secureCard`

#### Reply `progressInstantCredit`

- **Message text**: Booking an instant credit...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `instantCredit`

#### Reply `progressContactMerchant`

- **Message text**: Raising the dispute with the merchant...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `contactMerchant`

![The finished broker flow](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-flow.png)

When you are done, the flow matches the template's flow ([Path 2, Step 4](#step-4-follow-the-broker-flow-agentscript)). The built-in `done` reply isn't used by this use case. The Problems bar shows **echo done is not reachable from the trigger** as a warning, and you can leave it.

### Step 3.10. Add the policies

Select the broker or connection, scroll to **Policies** and click **Add policy**. Pick the policy (search by name), choose the **Direction** and set its **Configuration** fields. **Header Injection** has its own header list. Octoloom also adds each policy as an `exchange.json` dependency.

- Broker `dispute_broker`: **Rate Limiting** (inbound)
  - **rateLimits** (one entry each, **+**): maximumRequests `30`, timePeriodInMilliseconds `60000`
  - **exposeHeaders**: on
- Connection `fraud_agent_connection`: **Message Logging (outbound)** (outbound)
  - **loggingConfiguration** (one entry each, **+**): itemName `Upstream calls`, itemData `{'message': '#[attributes.method ++ " " ++ attributes.requestPath]', 'level': 'INFO', 'firstSection': True, 'secondSection': False}`
- Connection `merchant_agent_connection`: **Message Logging (outbound)** (outbound)
  - **loggingConfiguration** (one entry each, **+**): itemName `Upstream calls`, itemData `{'message': '#[attributes.method ++ " " ++ attributes.requestPath]', 'level': 'INFO', 'firstSection': True, 'secondSection': False}`
- Connection `transactions_mcp_connection`: **Message Logging (outbound)** (outbound)
  - **loggingConfiguration** (one entry each, **+**): itemName `Upstream calls`, itemData `{'message': '#[attributes.method ++ " " ++ attributes.requestPath]', 'level': 'INFO', 'firstSection': True, 'secondSection': False}`
- Connection `cards_mcp_connection`: **Message Logging (outbound)** (outbound)
  - **loggingConfiguration** (one entry each, **+**): itemName `Upstream calls`, itemData `{'message': '#[attributes.method ++ " " ++ attributes.requestPath]', 'level': 'INFO', 'firstSection': True, 'secondSection': False}`

![Policies on the broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/scratch-policy.png)

The template declares a policy once under `context.policies` and points to it from each connection. **Add policy** writes each policy on its connection instead. Both give the same result at runtime.

### Step 3.11. Validate, deploy and chat

Run **Validate** from the canvas CLI menu and fix anything in the Problems bar. Then follow Path 2 from [Validate and build](#step-5-validate-and-build) onwards: deploy (enter the secrets), wait for the green light, open the chat and send the same prompts. Your network answers like the template, because it is the same network, built by hand.

## What you learned

- How a deterministic network is built: an AgentScript flow decides every step; the LLM extracts and writes text.
- How the canvas, the inspector and the code view edit the same YAML.
- How to build the same network from a blank project with forms and menus only (Path 3).
- How policies are attached and checked with Governance.
- How authenticated connections use variables and secret variables.
- How to validate, build, deploy, chat and trace with Octoloom.

## Next

- Previous: [Flight Rebooking (fully mocked): governed](v2-flight-rebooking-governed.md)
- Same use case, plain variant: [Card Dispute (fully mocked)](v2-card-dispute.md)
- [All tutorials](index.md)

---
Generated from the `v2-card-dispute-secured` template (Octoloom `media/templates/v2-card-dispute-secured`). Screenshots use fake data.
