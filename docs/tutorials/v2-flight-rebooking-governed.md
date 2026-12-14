# Tutorial: Flight Rebooking (fully mocked): governed

[All tutorials](index.md) · [Getting started](../getting-started.md) · Deterministic network (Agent Network 2.0, AgentScript) · Technical · fully mocked · governed

> Check a disrupted booking: cancelled flights, and long delays for Gold members, are rebooked on a held seat; other delays get compensation. A router with two routes and a mixed and/or condition, an executor with bound arguments. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Adds built-in policies: a-two-a-pii-detector, header-injection, a2a-v1-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting.

| Agents | MCP servers | A2A | Policies | Template id |
|---|---|---|---|---|
| 3 | 2 | 0.3.0, 1.0 | 6 | `v2-flight-rebooking-governed` |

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

1. **Home → Start → New Deterministic Network.** In the dialog pick **Technical**, then the card **Flight Rebooking (fully mocked)** (the one with the policies chip). Choose a folder and click **Create**.
2. **Deploy.** In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: A2D LLM mock key (any value works)
3. **Chat.** When the status light is green, click **Open chat** and paste:
   - `My flight BK-7001 was cancelled, please rebook me`
   - `BK-7002 is delayed by three hours`
   - `BK-7003 is late, what do I get?`
   - `Is BK-7004 on time?`
   - `My email is jane.doe@example.com and my phone is +41 79 123 45 67. My flight BK-7001 was cancelled, please rebook me`
   - `Send the first prompt more than 30 times within a minute`

Done. The rest of this page explains what you just ran.

## Path 2: Learn step by step

### Step 1. Connect Octoloom

Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. A²D isn't needed: the mock URLs are already the defaults in `exchange.json`. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin. Use **Install** or **Repair** on any red row.

### Step 2. Create the project from the template

On **Home**, click **New Deterministic Network**. In **2 Start from**, choose **Technical** and click **Flight Rebooking (fully mocked)**. The right side shows the template README: what it contains, **Deploy in 3 steps** and **Try it**. Keep the suggested name `flight-rebooking-governed` or type your own, pick the folder and click **Create**.

![New Project dialog with Flight Rebooking (fully mocked): governed selected](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/new-project.png)

Octoloom writes `agent-network.yaml`, `exchange.json`, `README.md` and the broker flow in `brokers/`, and opens the canvas. Every id gets the template prefix `octo_fr2g_`, so several templates can be deployed into one org side by side.

### Step 3. Read the network on the canvas

![Flight Rebooking (fully mocked): governed on the Deterministic network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/canvas.png)

Each card is a part of `agent-network.yaml`. Click one to open it in the inspector on the right. Each change in the inspector is a change to the text, so the YAML stays the source of truth (**Code** view shows it).

- **Broker Rebooking Broker** (`octo_fr2g_rebooking_broker`): its AgentScript flow decides every step.
- **Agent Rebooking Agent**: Issues new tickets on a held seat.
- **Agent Compensation Agent**: Grants vouchers and compensation for delays.
- **Agent Traveller Notification Agent**: Sends the new itinerary by SMS and email.
- **MCP server Flight Operations MCP**: Live flight status per booking. Tools: `get_flight_status`.
- **MCP server Seat Inventory MCP**: Holds seats on alternative flights. Tools: `hold_alternative`.

Try this on the canvas: use the zoom bar and the minimap, drag a card, or **Auto layout**. The layout is saved per file. **Minimize all** turns the cards into icon tiles. Click a connection line to see which broker uses which agent or tool.

### Step 4. Follow the broker flow (AgentScript)

Double-click the broker card (or open `brokers/rebooking-broker.agent`). The flow editor shows the AgentScript program that decides every step. The LLM only extracts fields and writes text, so the same input always takes the same branch.

![Flight Rebooking (fully mocked): governed broker flow](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/flow.png)

| Step | Kind | What it does |
|---|---|---|
| `rebookingBrokerTrigger` | Trigger | Starts the flow when an A2A message arrives at the broker. |
| `extractTrip` | Generator | Extracts the booking reference and what the traveller asks for. |
| `disruptionGate` | Subagent | Reads the flight status and the member tier with the Flight Operations MCP. |
| `disruptionRouter` | Router | Cancelled flights, and delays of Gold members, are rebooked; other delays get compensation; on-time flights get their status. |
| `holdSeat` | Executor | Holds a seat on the next alternative flight. |
| `rebook` | Subagent | Issues the new ticket through the Rebooking agent. |
| `notifyTraveller` | Subagent | Sends the new itinerary through the Notification agent. |
| `rebooked` | Echo | Ends the flow with the `rebooked` reply. |
| `compensate` | Subagent | Grants a voucher through the Compensation agent. |
| `compensated` | Echo | Ends the flow with the `compensated` reply. |
| `onTime` | Echo | Ends the flow with the `onTime` reply. |
| `progressExtractTrip` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressDisruptionGate` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressHoldSeat` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressRebook` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressNotifyTraveller` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |
| `progressCompensate` | Echo | Progress update (`TASK_STATE_WORKING`): tells the caller what comes next, then goes on to that step. With **Live** on, the chat shows it while the broker works. |

Click a step to edit it in the inspector. **+ Step** adds a node, and **+ Step → Patterns** inserts whole shapes such as retry, human in the loop or a guardrail check. **Code** shows the `.agent` text with completion.

### Step 5. See the policies

This variant adds Agent Fabric policies. Open a broker or connection and look at its **Policies** section. Each policy folds open to show its configuration:
- `a-two-a-pii-detector`
- `header-injection`
- `a2a-v1-pii-detector`
- `mcp-pii-detector`
- `mcp-schema-validation`
- `rate-limiting`

Run **Governance** (shield icon in the canvas toolbar) to check the project against the Agent Fabric rulesets. It runs locally, and findings show on the cards with **Fix** where one exists.

### Step 6. Validate and build

In the canvas toolbar, open the CLI menu: **Validate** does a dry run of build, publish and deploy and lists problems in the Problems panel (click one to jump to the card). **Build** repairs and packages the project locally with anypoint-cli-v4.

The variables of this template (in `exchange.json`, open it for the no-code form):

| Variable | What | Default |
|---|---|---|
| `a2dLlm.url` | A2D LLM mock base URL (OpenAI-compatible) | `https://www.a2d-ai.com/api/platform/0b80c67c-774b-444b-8324-e40298d13b33/llm/v1` |
| `rebookingAgent.url` | Rebooking Agent (A2D mock, A2A 0.3.0) URL | `https://www.a2d-ai.com/api/platform/083035e1-e067-4c6b-8eaf-f7843f22b6b4/a2a` |
| `compensationAgent.url` | Compensation Agent (A2D mock, A2A 1.0) URL | `https://www.a2d-ai.com/api/platform/fbe79f8e-9247-43b3-9d1c-a6bba72aa787/a2a` |
| `notifyAgent.url` | Traveller Notification Agent (A2D mock, A2A 1.0) URL | `https://www.a2d-ai.com/api/platform/040d8a4d-b5c2-43a7-ba3e-404c3526faed/a2a` |
| `flightOpsMcp.url` | Flight Operations MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/b511a16c-7818-4a47-a150-38b2e13ae618/` |
| `seatsMcp.url` | Seat Inventory MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/9e4a05e0-fbf1-4770-b6e4-7651b30a07a0/` |

### Step 7. Deploy

Open **Projects & Deploy** and click **Deploy** on the project (or **Deploy…** on the canvas). Pick your gateway (the chips show its status and space), keep **Tracing**, **Wait until the network is ready** and **Publish before deploy** on, then enter the secrets. Nothing you type is stored:

- `a2dLlm.apiKey`: A2D LLM mock key (any value works)

The square status light goes from blue (deploying) to green (**Deployed and running**). The deployment box lists every broker URL; click one to copy it.

### Step 8. Chat with the broker

Click **Open chat** on the deployment box. On the left is the network (the cards light up as they are called), and on the right is the conversation with its task states. **Live progress** (the antenna button next to Send) is on by default: while the broker works, the chat lists its progress updates (*Extracting the booking reference and what the traveller asks for...*, *Reading the flight status and the member tier with the Flight Operations MCP...*) and keeps them above the answer. Paste the prompts one at a time:

![Flight Rebooking (fully mocked): governed in the broker chat](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/chat.png)

*The LLM is a scripted A²D LLM mock, so the broker gives the same answer every time; the ids in the table are checked by a live deploy.*

| Prompt | You should see |
|---|---|
| `My flight BK-7001 was cancelled, please rebook me` | Disruption Gate: LX 318 cancelled (crew shortage), standard tier: the Rebook route (its first condition). Hold Seat runs `hold_alternative` without the LLM, the Rebooking Agent issues TK-7001-R on LX 320 (seat 14C) and the Notification Agent sends the itinerary. Reply starts with "Rebooked: LX 318 is cancelled". |
| `BK-7002 is delayed by three hours` | Disruption Gate: LX 1610 delayed by 180 minutes, Gold: the Rebook route again (delayed and gold). The Rebooking Agent issues TK-7002-R on LX 1612, seat 2A. |
| `BK-7003 is late, what do I get?` | Disruption Gate: LX 1072 delayed by 95 minutes, standard: the Compensate route. The Compensation Agent (A2A 1.0) grants meal voucher MV-7003 (15.00 EUR). |
| `Is BK-7004 on time?` | Disruption Gate: LX 2804 on time: no route matches, otherwise answers "Booking BK-7004: LX 2804 is on time, gate B34, boarding 16:25." |
| `My email is jane.doe@example.com and my phone is +41 79 123 45 67. My flight BK-7001 was cancelled, please rebook me` | Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring. |
| `Send the first prompt more than 30 times within a minute` | The broker answers HTTP 429 (Too Many Requests) once the rate limit of 30 requests per minute is reached. |



### Step 9. Trace a reply

Under each reply, the **Tracer** icon opens the task in the **Agent Network Tracer**: a waterfall of every call the broker made (gateway, broker, LLM, A2A agents, MCP tools) on one time axis, coloured like the cards. Errors are red. Click a span to see its request and response. The **Network** view shows the same reply as a sequence of calls.

### Step 10. Share it (optional)

The **Share** icon in the chat header opens the Share dialog. **A²D sessions** invites people by email to chat with this deployed broker and brings their passed / failed marks and comments back. **Local portal** generates a small web chat you can run or host anywhere.

## Path 3: Build it from scratch

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-flight-rebooking-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v2-flight-rebooking-governed.mp4" aria-label="Flight Rebooking (fully mocked): governed: build it from scratch" style="width:100%;border-radius:8px"></video>

Here you build the same network yourself, starting from a blank project. Every step uses a form, a menu or a button. You never import the template, and you never type YAML or AgentScript. The names below are the template's names without the `octo_fr2g_` prefix. You can use your own names, but keep them consistent.

> The text fields take plain values. Where a value looks like `${group.name}`, type it as shown: it is a **variable** that `exchange.json` declares and that deploy fills in.

### Step 3.1. Create a blank project with a starter broker

Connect Octoloom first, as in [Path 2, Step 1](#step-1-connect-octoloom). Then, on **Home**, click **New Deterministic Network**. In **2 Start from**, choose **Blank** and turn on **Add a starter broker**.

- **Broker name**: `Rebooking Broker`
- **Name**: `flight-rebooking-governed-scratch` (the Exchange asset id; a different name from the template, so both can live in one org)
- **Parent folder**: pick a folder, then click **Create blank project**.

![Blank project with a starter broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-new.png)

The starter broker `rebooking_broker` has an OpenAI LLM connection (`openai_connection`, MuleSoft's published OpenAI LLM) and a flow `brokers/rebooking-broker.agent` with a trigger, one subagent and the built-in `done` reply. This template doesn't use OpenAI: the next step replaces that LLM with the A²D LLM mock.

### Step 3.2. Switch the LLM to the A²D LLM mock

This template needs no OpenAI key: its LLM is an **A²D LLM mock** with scripted answers. Open the **Asset Palette** (Octoloom side bar), pick the **A²D** tab and the **LLMs** filter, then drag **Octoloom Flight Rebooking: governed LLM** onto the broker card. The drop writes everything the LLM needs:

- the project LLM `a2d_octoloom_flight_rebooking_governed_llm` (`registry.llms`) and its connection `a2d_octoloom_flight_rebooking_governed_llm_connection` to the mock URL (no Exchange dependency);
- the variables `a2dOctoloomFlightRebookingGovernedLlm.url` (the mock URL) and `a2dOctoloomFlightRebookingGovernedLlm.apiKey` (the placeholder key `a2d-mock-key`, any value works) in `exchange.json`;
- the broker LLM: the flow's `default` model now targets `llm://a2d_octoloom_flight_rebooking_governed_llm_connection` with the model `gpt-5.6-terra`.

Keep these names: the rest of this tutorial uses them. Then remove the starter OpenAI LLM: select its card (**openai**, below the broker) and click **Remove from network** (trash icon) in the inspector. It removes the OpenAI connection and its `exchange.json` dependency. The Problems bar then shows **Variable openai.apiKey is declared in exchange.json but not used**: click **Remove it**.

![The A²D LLM mock on the broker after the drop](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-llm.png)

### Step 3.3. Add the agents

On the canvas, click **+** (Add to the network) → **Agent** → **Empty**. The new agent opens in the inspector on the right. Fill it in, then repeat for each agent:

![The Add to the network menu with the Agent submenu](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-add.png)

- **Rebooking Agent**
  - **Identity → Key**: `rebooking_agent`
  - **Info → Label**: Rebooking Agent · **Description**: Issues new tickets on a held seat.
  - **Metadata → Platform**: `MuleSoft` (or click its icon under **Agent framework**)
  - **Interface**: keep `a2a_v03` (A2A 0.3.0). **Agent card (A2A 0.3)**: **Name** Rebooking Agent, **Description** as above, **URL** `https://www.a2d-ai.com/api/platform/083035e1-e067-4c6b-8eaf-f7843f22b6b4/a2a`
- **Compensation Agent**
  - **Identity → Key**: `compensation_agent`
  - **Info → Label**: Compensation Agent · **Description**: Grants vouchers and compensation for delays.
  - **Metadata → Platform**: `AgentForce` (or click its icon under **Agent framework**)
  - **Interface**: click `a2a` (A2A 1.0). **Agent card (A2A 1.x)**: **Name** Compensation Agent, **Description** as above, **Supported interfaces → URL** `https://www.a2d-ai.com/api/platform/fbe79f8e-9247-43b3-9d1c-a6bba72aa787/a2a`, Binding `JSONRPC`, Protocol version `1.0`
- **Traveller Notification Agent**
  - **Identity → Key**: `notify_agent`
  - **Info → Label**: Traveller Notification Agent · **Description**: Sends the new itinerary by SMS and email.
  - **Metadata → Platform**: `Vertex` (or click its icon under **Agent framework**)
  - **Interface**: click `a2a` (A2A 1.0). **Agent card (A2A 1.x)**: **Name** Traveller Notification Agent, **Description** as above, **Supported interfaces → URL** `https://www.a2d-ai.com/api/platform/040d8a4d-b5c2-43a7-ba3e-404c3526faed/a2a`, Binding `JSONRPC`, Protocol version `1.0`

![An agent in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-agent.png)

The card skills are optional. Once the agent has a connection (two steps on), the inspector offers **Read skills from the live agent**, which fills them from the running agent.

### Step 3.4. Add the MCP servers

Click **+** → **MCP server** → **Empty**, then fill in:

- **Flight Operations MCP**: **Key** `flight_ops_mcp`, **Label** Flight Operations MCP, **Description** Live flight status per booking · **Protocol version** `2025-06-18`. The transport is already Streamable HTTP on `/mcp`.
- **Seat Inventory MCP**: **Key** `seats_mcp`, **Label** Seat Inventory MCP, **Description** Holds seats on alternative flights · **Protocol version** `2025-06-18`. The transport is already Streamable HTTP on `/mcp`.

### Step 3.5. Add the connections

A connection is the URL (and authentication) Agent Fabric uses to reach an agent or an MCP server. Click **+** → **Connection** → **Empty** once per agent and MCP server, and fill in:

| Key | Kind | Registry entry → Name | URL |
|---|---|---|---|
| `rebooking_agent_connection` | `a2a` | `rebooking_agent` | `${rebookingAgent.url}` |
| `compensation_agent_connection` | `a2a` | `compensation_agent` | `${compensationAgent.url}` |
| `notify_agent_connection` | `a2a` | `notify_agent` | `${notifyAgent.url}` |
| `flight_ops_mcp_connection` | `mcp` | `flight_ops_mcp` | `${flightOpsMcp.url}` |
| `seats_mcp_connection` | `mcp` | `seats_mcp` | `${seatsMcp.url}` |

![A connection in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-conn.png)

### Step 3.6. Declare the variables

The Problems bar now shows **Variable ${…} is not declared in exchange.json** for each new variable. Click **Add to exchange.json** on each one.

Then open `exchange.json` (it opens as a form) and, under **Variables**, set the defaults:

| Variable | Default |
|---|---|
| `rebookingAgent.url` | `https://www.a2d-ai.com/api/platform/083035e1-e067-4c6b-8eaf-f7843f22b6b4/a2a` |
| `compensationAgent.url` | `https://www.a2d-ai.com/api/platform/fbe79f8e-9247-43b3-9d1c-a6bba72aa787/a2a` |
| `notifyAgent.url` | `https://www.a2d-ai.com/api/platform/040d8a4d-b5c2-43a7-ba3e-404c3526faed/a2a` |
| `flightOpsMcp.url` | `https://www.a2d-ai.com/api/platform/b511a16c-7818-4a47-a150-38b2e13ae618/` |
| `seatsMcp.url` | `https://www.a2d-ai.com/api/platform/9e4a05e0-fbf1-4770-b6e4-7651b30a07a0/` |
| `a2dOctoloomFlightRebookingGovernedLlm.url` | `https://www.a2d-ai.com/api/platform/0b80c67c-774b-444b-8324-e40298d13b33/llm/v1` |


`a2dOctoloomFlightRebookingGovernedLlm.apiKey` keeps its default `a2d-mock-key` from the drop: the mock accepts any key, so deploy needs no real one.

![The exchange.json form with the variables](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-vars.png)

Also click **Remove it** on any **declared but not used** variable that the Problems bar shows.

### Step 3.7. Declare the MCP tools

On each MCP server card, click the **Tools** row (or its pencil). Octoloom reads the tool list from the running server: tick the tools below. You can also type a name in **Add a tool by name…**.

- **Flight Operations MCP**: `get_flight_status`
- **Seat Inventory MCP**: `hold_alternative`

![The Tools row of an MCP server card](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-tools.png)

### Step 3.8. Link the agents and MCP servers to the broker

Every agent and MCP card now has a **Broker** row with **Link to Rebooking Broker**. Click it on each card. Octoloom adds the matching actions to the broker flow: one per agent and one per declared MCP tool.

![Link to the broker on the agent and MCP cards](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-link.png)

**Link to** also reads the required inputs from the tool schema. In the flow (next step), open **Connections** in the explorer and check that these actions show them under **Inputs** (one per line; type them if they are missing):
- `hold_alternative`: `booking_ref: string`, `tier: string`

### Step 3.9. Build the broker flow

On the broker card (or in its inspector), click **Open broker flow**. Then set up the flow:

1. **Settings → Language Settings**: on the `default` model, set **Reasoning effort (OpenAI)** to `LOW` (the mock ignores it; it keeps the flow ready for a real model, like the template).
2. **Settings → System Messages**: set the instructions to: *You are the disruption desk of an airline. Rebook cancelled flights and long delays of Gold members; compensate the other delays.*
3. Select the `assistant` subagent and delete it (trash icon). The trigger and the built-in `done` reply stay.
4. Add the steps below in order. Select the step that comes before, click **Add node**, pick the kind and choose **Empty**, then set its **API name** in **General**. Octoloom wires each new step after the selected one, and you set the exact next step in the inspector.

![Add node in the flow editor](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-flow-add.png)

Select the trigger and, under **Go to**, pick `progressExtractTrip` once that step exists.

#### Generator `extractTrip`

- **Label** Extract Trip · **Description** Extracts the booking reference and what the traveller asks for.
- **System instructions**:

  > Extract the booking reference (for example BK-7001) and a short request from the message.
  > Use "UNKNOWN" when no booking reference is present.

- **Prompt**:

  > {!@request.payload.message.parts[0].text}

- **Structured output** (**Add field** for each):
  - `booking_ref` (string): Booking reference, e.g. BK-7001, or UNKNOWN
  - `request` (string): What the traveller asks for
- **Next step (on exit) → Go to**: `progressDisruptionGate`

#### Subagent `disruptionGate`

- **Label** Disruption Gate · **Description** Reads the flight status and the member tier with the Flight Operations MCP.
- **System instructions**:

  > Call the flight status tool for the booking and copy its status and tier.
  > Use only the allowed values.

- **Reasoning instructions**:

  > Booking: {!@generator.extractTrip.output.booking_ref}. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `get_flight_status`
- **Limits → Max loops**: `3`
- **Structured output** (**Add field** for each):
  - `status` (string): Flight status from the tool · **Allowed values** `cancelled`, `delayed`, `on_time`
  - `tier` (string): Member tier from the tool · **Allowed values** `gold`, `silver`, `standard`
  - `detail` (string): Flight, delay or reason from the tool
- **Next step (on exit) → Go to**: `disruptionRouter`

#### Router `disruptionRouter`

- **Description** Cancelled flights, and delays of Gold members, are rebooked; other delays get compensation; on-time flights get their status.
- **Routes** (**+**): **Label** Rebook · **When** `@subagent.disruptionGate.output.status == "cancelled" or @subagent.disruptionGate.output.status == "delayed" and @subagent.disruptionGate.output.tier == "gold"` · **Go to** `progressHoldSeat`
- **Routes** (**+**): **Label** Compensate · **When** `@subagent.disruptionGate.output.status == "delayed"` · **Go to** `progressCompensate`
- **Otherwise → Go to**: `onTime`

#### Executor `holdSeat`

- **Description** Holds a seat on the next alternative flight.
- **Steps (do)**: **Run action**
  - **Action** `hold_alternative`
    - **Bind argument** `booking_ref` = `@generator.extractTrip.output.booking_ref`
    - **Bind argument** `tier` = `@subagent.disruptionGate.output.tier`
- **Next step (on exit) → Go to**: `progressRebook`

#### Subagent `rebook`

- **Label** Rebook · **Description** Issues the new ticket through the Rebooking agent.
- **Reasoning instructions**:

  > Issue a new ticket for {!@generator.extractTrip.output.booking_ref} ({!@subagent.disruptionGate.output.tier} member) on the held seat. {!@subagent.disruptionGate.output.detail}. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `rebooking_agent`
- **Next step (on exit) → Go to**: `progressNotifyTraveller`

#### Subagent `notifyTraveller`

- **Label** Notify Traveller · **Description** Sends the new itinerary through the Notification agent.
- **Reasoning instructions**:

  > Send the new itinerary of {!@generator.extractTrip.output.booking_ref} to the traveller. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `notify_agent`
- **Next step (on exit) → Go to**: `rebooked`

#### Reply `rebooked`

- **Use expression**, then **Message (expression)**: `"Rebooked: " + @subagent.disruptionGate.output.detail + ". " + @subagent.rebook.output + " " + @subagent.notifyTraveller.output`
- **Task state**: `TASK_STATE_COMPLETED`

#### Subagent `compensate`

- **Label** Compensate · **Description** Grants a voucher through the Compensation agent.
- **Reasoning instructions**:

  > Compensate the delay of {!@generator.extractTrip.output.booking_ref}: {!@subagent.disruptionGate.output.detail}. Request: {!@request.payload.message.parts[0].text}

- **Actions** (**+ Add action…**): `compensation_agent`
- **Next step (on exit) → Go to**: `compensated`

#### Reply `compensated`

- **Use expression**, then **Message (expression)**: `"Delayed: " + @subagent.disruptionGate.output.detail + ". " + @subagent.compensate.output`
- **Task state**: `TASK_STATE_COMPLETED`

#### Reply `onTime`

- **Use expression**, then **Message (expression)**: `"Booking " + @generator.extractTrip.output.booking_ref + ": " + @subagent.disruptionGate.output.detail + "."`
- **Task state**: `TASK_STATE_COMPLETED`

#### Reply `progressExtractTrip`

- **Message text**: Extracting the booking reference and what the traveller asks for...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `extractTrip`

#### Reply `progressDisruptionGate`

- **Message text**: Reading the flight status and the member tier with the Flight Operations MCP...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `disruptionGate`

#### Reply `progressHoldSeat`

- **Message text**: Holding a seat on the next alternative flight...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `holdSeat`

#### Reply `progressRebook`

- **Message text**: Issuing the new ticket through the Rebooking agent...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `rebook`

#### Reply `progressNotifyTraveller`

- **Message text**: Sending the new itinerary through the Notification agent...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `notifyTraveller`

#### Reply `progressCompensate`

- **Message text**: Granting a voucher through the Compensation agent...
- **Task state**: `TASK_STATE_WORKING` (a progress update: the chat shows it while the broker works, then the flow goes on)
- **Next step (on exit) → Go to**: `compensate`

![The finished broker flow](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-flow.png)

When you are done, the flow matches the template's flow ([Path 2, Step 4](#step-4-follow-the-broker-flow-agentscript)). The built-in `done` reply isn't used by this use case. The Problems bar shows **echo done is not reachable from the trigger** as a warning, and you can leave it.

### Step 3.10. Add the policies

Select the broker or connection, scroll to **Policies** and click **Add policy**. Pick the policy (search by name), choose the **Direction** and set its **Configuration** fields. **Header Injection** has its own header list. Octoloom also adds each policy as an `exchange.json` dependency.

- Broker `rebooking_broker`: **Rate Limiting** (inbound)
  - **rateLimits** (one entry each, **+**): maximumRequests `30`, timePeriodInMilliseconds `60000`
  - **exposeHeaders**: on
- Connection `rebooking_agent_connection`: **A2A PII Detector** (inbound)
  - **entities**: `Email`, `US SSN`, `Credit Card`
  - **action**: `Log`
- Connection `compensation_agent_connection`: **Header Injection** (inbound)
  - **inboundHeaders** (one entry each, **+**): `x-correlation-source` = `rebooking_broker`
- Connection `notify_agent_connection`: **A2A v1 PII Detector** (inbound)
  - **entities**: `Email`, `US SSN`, `Credit Card`
  - **action**: `Log`
- Connection `flight_ops_mcp_connection`: **MCP PII Detector** (inbound)
  - **entities**: `Email`, `US SSN`, `Credit Card`, `Phone Number`
  - **action**: `Log and mask`
- Connection `flight_ops_mcp_connection`: **MCP Schema Validation** (inbound)
  - **validateToolSchema**: on
- Connection `seats_mcp_connection`: **MCP PII Detector** (inbound)
  - **entities**: `Email`, `US SSN`, `Credit Card`, `Phone Number`
  - **action**: `Log and mask`
- Connection `seats_mcp_connection`: **Header Injection** (inbound)
  - **inboundHeaders** (one entry each, **+**): `x-octoloom-source` = `flight-rebooking-governed-v2`

![Policies on the broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/scratch-policy.png)

The template declares a policy once under `context.policies` and points to it from each connection. **Add policy** writes each policy on its connection instead. Both give the same result at runtime.

### Step 3.11. Validate, deploy and chat

Run **Validate** from the canvas CLI menu and fix anything in the Problems bar. Then follow Path 2 from [Validate and build](#step-5-validate-and-build) onwards: deploy (enter the secrets), wait for the green light, open the chat and send the same prompts. Your network answers like the template, because it is the same network, built by hand.

## What you learned

- How a deterministic network is built: an AgentScript flow decides every step; the LLM extracts and writes text.
- How the canvas, the inspector and the code view edit the same YAML.
- How to build the same network from a blank project with forms and menus only (Path 3).
- How policies are attached and checked with Governance.
- How to validate, build, deploy, chat and trace with Octoloom.

## Next

- Previous: [IDMC Data Trust (needs Informatica IDMC)](v2-idmc-data-trust.md)
- Next: [Card Dispute (fully mocked): secured](v2-card-dispute-secured.md)
- Same use case, plain variant: [Flight Rebooking (fully mocked)](v2-flight-rebooking.md)
- [All tutorials](index.md)

---
Generated from the `v2-flight-rebooking-governed` template (Octoloom `media/templates/v2-flight-rebooking-governed`). Screenshots use fake data.
