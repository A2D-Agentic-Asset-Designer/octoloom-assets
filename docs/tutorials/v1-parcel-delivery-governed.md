# Tutorial: Parcel Delivery (fully mocked): governed

[All tutorials](index.md) · [Getting started](../getting-started.md) · Probabilistic network (Agent Network 1.0, LLM broker) · Technical · fully mocked · governed

> A parcel desk tracks parcels, redirects a missed delivery to a pick-up locker and opens claims for damaged parcels: two agents, three tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Adds built-in policies: rate-limiting, mcp-pii-detector, mcp-schema-validation, header-injection, a-two-a-pii-detector, a-two-a-prompt-decorator.

| Agents | MCP servers | A2A | Policies | Template id |
|---|---|---|---|---|
| 2 | 3 | 0.3.0 | 6 | `v1-parcel-delivery-governed` |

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

1. **Home → Start → New Probabilistic Network.** In the dialog pick **Technical**, then the card **Parcel Delivery (fully mocked)** (the one with the policies chip). Choose a folder and click **Create**.
2. **Deploy.** In `exchange.json`, fill in `ingressgw.url` (ingress gateway base url). In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `a2dLlm.apiKey`: A2D LLM mock key (any value works)
3. **Chat.** When the status light is green, click **Open chat** and paste:
   - `Where is parcel PX-4100?`
   - `PX-4200 was missed, send it to a locker`
   - `PX-4300 arrived damaged`
   - `My email is jane.doe@example.com and my phone is +41 79 123 45 67. Where is parcel PX-4100?`
   - `Send the first prompt more than 30 times within a minute`

Done. The rest of this page explains what you just ran.

## Path 2: Learn step by step

### Step 1. Connect Octoloom

Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. A²D isn't needed: the mock URLs are already the defaults in `exchange.json`. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin. Use **Install** or **Repair** on any red row.

### Step 2. Create the project from the template

On **Home**, click **New Probabilistic Network**. In **2 Start from**, choose **Technical** and click **Parcel Delivery (fully mocked)**. The right side shows the template README: what it contains, **Deploy in 3 steps** and **Try it**. Keep the suggested name `parcel-delivery-governed` or type your own, pick the folder and click **Create**.

![New Project dialog with Parcel Delivery (fully mocked): governed selected](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/new-project.png)

Octoloom writes `agent-network.yaml`, `exchange.json`, `README.md`, and opens the canvas. Every id gets the template prefix `octo_pd1g_`, so several templates can be deployed into one org side by side.

### Step 3. Read the network on the canvas

![Parcel Delivery (fully mocked): governed on the Probabilistic network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/canvas.png)

Each card is a part of `agent-network.yaml`. Click one to open it in the inspector on the right. Each change in the inspector is a change to the text, so the YAML stays the source of truth (**Code** view shows it).

- **Broker octo_pd1g_parcel-broker** (`octo_pd1g_parcel-broker`): the LLM decides which agent or tool to call from its instructions.
  - Instructions:
    - You are the customer desk of a parcel service.
    - Always read the parcel first with the tracking tool (for example PX-4100).
    - For a missed delivery that should go to a locker, find a locker for the postcode and ask the Redelivery agent to redirect the parcel.
    - For a damaged parcel, ask the Claims agent to open a claim with the declared value.
    - Answer with the references, places and times.
- **Agent Redelivery Agent**: Redirects parcels to lockers or a new date.
- **Agent Claims Agent**: Opens damage and loss claims.
- **MCP server Parcel Tracking MCP**: Parcel status and history. Tools: `track_parcel`.
- **MCP server Pick-up Lockers MCP**: Pick-up lockers by postcode. Tools: `find_locker`.
- **MCP server Address Book MCP**: Delivery addresses of customers. Tools: `get_address`.

Try this on the canvas: use the zoom bar and the minimap, drag a card, or **Auto layout**. The layout is saved per file. **Minimize all** turns the cards into icon tiles. Click a connection line to see which broker uses which agent or tool.

### Step 4. See the policies

This variant adds Agent Fabric policies. Open a broker or connection and look at its **Policies** section. Each policy folds open to show its configuration:
- `rate-limiting`
- `mcp-pii-detector`
- `mcp-schema-validation`
- `header-injection`
- `a-two-a-pii-detector`
- `a-two-a-prompt-decorator`

Run **Governance** (shield icon in the canvas toolbar) to check the project against the Agent Fabric rulesets. It runs locally, and findings show on the cards with **Fix** where one exists.

### Step 5. Validate and build

In the canvas toolbar, open the CLI menu: **Validate** does a dry run of build, publish and deploy and lists problems in the Problems panel (click one to jump to the card). **Build** repairs and packages the project locally with anypoint-cli-v4.

The variables of this template (in `exchange.json`, open it for the no-code form):

| Variable | What | Default |
|---|---|---|
| `ingressgw.url` | Ingress gateway base URL (the broker is served under it) | (fill in) |
| `a2dLlm.url` | A2D LLM mock base URL (OpenAI-compatible) | `https://www.a2d-ai.com/api/platform/87fce565-5b53-4d82-b258-8f1887d1c63d/llm/v1` |
| `trackingMcp.url` | Parcel Tracking MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/d68a50bc-2e61-440b-8e93-7e9c5e857740/` |
| `lockersMcp.url` | Pick-up Lockers MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/b6332438-1b45-4daa-b512-8d9fb46310bd/` |
| `addressMcp.url` | Address Book MCP (A2D mock) base URL | `https://www.a2d-ai.com/api/platform/076c60d8-c87a-4f50-a8cf-8abd8e95dc48/` |
| `redeliveryAgent.url` | Redelivery Agent (A2D mock, A2A 0.3.0) URL | `https://www.a2d-ai.com/api/platform/59e84466-1772-4413-8e5f-fadc7a95d3df/a2a` |
| `claimsAgent.url` | Claims Agent (A2D mock, A2A 0.3.0) URL | `https://www.a2d-ai.com/api/platform/ea2a0401-9d51-4e4e-91be-a4233f0ca2f2/a2a` |

### Step 6. Deploy

Open **Projects & Deploy** and click **Deploy** on the project (or **Deploy…** on the canvas). Pick your gateway (the chips show its status and space), keep **Tracing**, **Wait until the network is ready** and **Publish before deploy** on, then enter the secrets. Nothing you type is stored:

- `a2dLlm.apiKey`: A2D LLM mock key (any value works)

For a probabilistic network, also fill `ingressgw.url` in `exchange.json` (your ingress gateway base URL) before you deploy.

The square status light goes from blue (deploying) to green (**Deployed and running**). The deployment box lists every broker URL; click one to copy it.

### Step 7. Chat with the broker

Click **Open chat** on the deployment box. On the left is the network (the cards light up as they are called), and on the right is the conversation with its task states. Paste the prompts one at a time:

![Parcel Delivery (fully mocked): governed in the broker chat](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/chat.png)

*The LLM is a scripted A²D LLM mock, so the broker gives the same answer every time; the ids in the table are checked by a live deploy.*

| Prompt | You should see |
|---|---|
| `Where is parcel PX-4100?` | Parcel Tracking MCP `track_parcel`: out for delivery from the Basel depot, arrives today 14:00-16:00. |
| `PX-4200 was missed, send it to a locker` | Four calls in a row: `track_parcel` (delivery missed), Address Book `get_address` (Hardstrasse 201, 8004 Zurich), Pick-up Lockers `find_locker` (LK-8004-B) and the Redelivery Agent (pick-up code 552 914, ready tomorrow from 10:00). |
| `PX-4300 arrived damaged` | `track_parcel` (delivered 2026-12-11, declared value 120 CHF), then the Claims Agent opens CL-4300 for 120.00 CHF. |
| `My email is jane.doe@example.com and my phone is +41 79 123 45 67. Where is parcel PX-4100?` | Same answer as the first prompt. The PII detector policies log the email and phone number; on the MCP connections with the MCP PII detector they are masked before the tool sees them. Check the policy logs in Anypoint Monitoring. |
| `Send the first prompt more than 30 times within a minute` | The broker answers HTTP 429 (Too Many Requests) once the rate limit of 60 requests per minute is reached. |



### Step 8. Trace a reply

Under each reply, the **Tracer** icon opens the task in the **Agent Network Tracer**: a waterfall of every call the broker made (gateway, broker, LLM, A2A agents, MCP tools) on one time axis, coloured like the cards. Errors are red. Click a span to see its request and response. The **Network** view shows the same reply as a sequence of calls.

### Step 9. Share it (optional)

The **Share** icon in the chat header opens the Share dialog. **A²D sessions** invites people by email to chat with this deployed broker and brings their passed / failed marks and comments back. **Local portal** generates a small web chat you can run or host anywhere.

## Path 3: Build it from scratch

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v1-parcel-delivery-governed.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/tut/tut-v1-parcel-delivery-governed.mp4" aria-label="Parcel Delivery (fully mocked): governed: build it from scratch" style="width:100%;border-radius:8px"></video>

Here you build the same network yourself, starting from a blank project. Every step uses a form, a menu or a button. You never import the template, and you never type YAML. The names below are the template's names without the `octo_pd1g_` prefix. You can use your own names, but keep them consistent.

> The text fields take plain values. Where a value looks like `${group.name}`, type it as shown: it is a **variable** that `exchange.json` declares and that deploy fills in.

### Step 3.1. Create a blank project with a starter broker

Connect Octoloom first, as in [Path 2, Step 1](#step-1-connect-octoloom). Then, on **Home**, click **New Probabilistic Network**. In **2 Start from**, choose **Blank** and turn on **Add a starter broker**.

- **Broker name**: `parcel-broker`
- **Name**: `parcel-delivery-governed-scratch` (the Exchange asset id; a different name from the template, so both can live in one org)
- **Parent folder**: pick a folder, then click **Create blank project**.

![Blank project with a starter broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-new.png)

The starter broker is an LLM broker with an OpenAI LLM (`openai` provider, `openai-connection`) and default instructions. This template doesn't use OpenAI: the next step replaces that LLM with the A²D LLM mock.

### Step 3.2. Switch the LLM to the A²D LLM mock

This template needs no OpenAI key: its LLM is an **A²D LLM mock** with scripted answers. Open the **Asset Palette** (Octoloom side bar), pick the **A²D** tab and the **LLMs** filter, then drag **Octoloom Parcel Delivery: governed LLM** onto the broker card. The drop writes everything the LLM needs:

- the project LLM `a2d-octoloom-parcel-delivery-governed-llm` (`llmProviders`) and its connection `a2d-octoloom-parcel-delivery-governed-llm-connection` to the mock URL (no Exchange dependency);
- the variables `a2dOctoloomParcelDeliveryGovernedLlm.url` (the mock URL) and `a2dOctoloomParcelDeliveryGovernedLlm.apiKey` (the placeholder key `a2d-mock-key`, any value works) in `exchange.json`;
- the broker LLM: the broker now uses the mock with its model `gpt-5.6-terra`.

Keep these names: the rest of this tutorial uses them. Then remove the starter OpenAI LLM: select its card (**OpenAI**, below the broker) and click **Remove from network** (trash icon) in the inspector. It removes the OpenAI connection. The Problems bar then shows **Variable openai.apiKey is declared in exchange.json but not used**: click **Remove it**.

![The A²D LLM mock on the broker after the drop](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-llm.png)

### Step 3.3. Add the agents

On the canvas, click **+** (Add to the network) → **Agent** → **Empty**. The new agent opens in the inspector on the right. Fill it in, then repeat for each agent:

![The Add to the network menu with the Agent submenu](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-add.png)

- **Redelivery Agent**
  - **Identity → Key**: `redelivery-agent`
  - **Label**: Redelivery Agent · **Description**: Redirects parcels to lockers or a new date.
  - **Metadata → Platform**: `MuleSoft` (or click its icon under **Agent framework**)
  - **Agent card**: **Name** Redelivery Agent, **Description** as above, **URL** `${redeliveryAgent.url}`, **Protocol version** `0.3.0`
- **Claims Agent**
  - **Identity → Key**: `claims-agent`
  - **Label**: Claims Agent · **Description**: Opens damage and loss claims.
  - **Metadata → Platform**: `Snowflake` (or click its icon under **Agent framework**)
  - **Agent card**: **Name** Claims Agent, **Description** as above, **URL** `${claimsAgent.url}`, **Protocol version** `0.3.0`

![An agent in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-agent.png)

The card skills are optional. Once the agent has a connection (two steps on), the inspector offers **Read skills from the live agent**, which fills them from the running agent.

### Step 3.4. Add the MCP servers

Click **+** → **MCP server** → **Empty**, then fill in:

- **Parcel Tracking MCP**: **Key** `tracking-mcp`, **Label** Parcel Tracking MCP, **Description** Parcel status and history. The transport is already Streamable HTTP on `/mcp`.
- **Pick-up Lockers MCP**: **Key** `lockers-mcp`, **Label** Pick-up Lockers MCP, **Description** Pick-up lockers by postcode. The transport is already Streamable HTTP on `/mcp`.
- **Address Book MCP**: **Key** `address-mcp`, **Label** Address Book MCP, **Description** Delivery addresses of customers. The transport is already Streamable HTTP on `/mcp`.

### Step 3.5. Add the connections

A connection is the URL (and authentication) Agent Fabric uses to reach an agent or an MCP server. Click **+** → **Connection** → **Empty** once per agent and MCP server, and fill in:

| Key | Kind | Target → Name | URL |
|---|---|---|---|
| `tracking-mcp-connection` | `mcp` | `tracking-mcp` | `${trackingMcp.url}` |
| `lockers-mcp-connection` | `mcp` | `lockers-mcp` | `${lockersMcp.url}` |
| `address-mcp-connection` | `mcp` | `address-mcp` | `${addressMcp.url}` |
| `redelivery-agent-connection` | `agent` | `redelivery-agent` | `${redeliveryAgent.url}` |
| `claims-agent-connection` | `agent` | `claims-agent` | `${claimsAgent.url}` |

![A connection in the inspector](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-conn.png)

### Step 3.6. Declare the variables

The Problems bar now shows **Variable ${…} is not declared in exchange.json** for each new variable. Click **Add to exchange.json** on each one.

Then open `exchange.json` (it opens as a form) and, under **Variables**, set the defaults:

| Variable | Default |
|---|---|
| `ingressgw.url` | (your ingress gateway URL) |
| `trackingMcp.url` | `https://www.a2d-ai.com/api/platform/d68a50bc-2e61-440b-8e93-7e9c5e857740/` |
| `lockersMcp.url` | `https://www.a2d-ai.com/api/platform/b6332438-1b45-4daa-b512-8d9fb46310bd/` |
| `addressMcp.url` | `https://www.a2d-ai.com/api/platform/076c60d8-c87a-4f50-a8cf-8abd8e95dc48/` |
| `redeliveryAgent.url` | `https://www.a2d-ai.com/api/platform/59e84466-1772-4413-8e5f-fadc7a95d3df/a2a` |
| `claimsAgent.url` | `https://www.a2d-ai.com/api/platform/ea2a0401-9d51-4e4e-91be-a4233f0ca2f2/a2a` |
| `a2dOctoloomParcelDeliveryGovernedLlm.url` | `https://www.a2d-ai.com/api/platform/87fce565-5b53-4d82-b258-8f1887d1c63d/llm/v1` |


`a2dOctoloomParcelDeliveryGovernedLlm.apiKey` keeps its default `a2d-mock-key` from the drop: the mock accepts any key, so deploy needs no real one.

![The exchange.json form with the variables](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-vars.png)

### Step 3.7. Declare the MCP tools

On each MCP server card, click the **Tools** row (or its pencil). Octoloom reads the tool list from the running server: tick the tools below. You can also type a name in **Add a tool by name…**.

- **Parcel Tracking MCP**: `track_parcel`
- **Pick-up Lockers MCP**: `find_locker`
- **Address Book MCP**: `get_address`

![The Tools row of an MCP server card](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-tools.png)

### Step 3.8. Give the broker its agents and tools

Select the broker `parcel-broker`. In the inspector:

1. Click **Agents (0)**. In **Add existing agent…**, pick each agent and click **Add**: `redelivery-agent`, `claims-agent`.
2. Click **MCP servers (0)**. Add each server with **Add existing MCP server…**, then tick its **Allowed tools**:
   - `tracking-mcp`: `track_parcel`
   - `lockers-mcp`: `find_locker`
   - `address-mcp`: `get_address`

![The MCP servers of the broker with their allowed tools](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-links.png)

### Step 3.9. Write the broker instructions

Back in the broker inspector, open **Instructions and limits**. Replace the default instruction with these entries, one per line:

- You are the customer desk of a parcel service.
- Always read the parcel first with the tracking tool (for example PX-4100).
- For a missed delivery that should go to a locker, find a locker for the postcode and ask the Redelivery agent to redirect the parcel.
- For a damaged parcel, ask the Claims agent to open a claim with the declared value.
- Answer with the references, places and times.

Set **Max number of loops** `25`, **Max consecutive errors** `3` and **Task timeout (s)** `90`.

Optionally, fill the broker's **Agent card (A2A 0.3.0)** description: *A parcel desk tracks parcels, redirects a missed delivery to a pick-up locker and opens claims for damaged parcels: two agents, three tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.*

![The broker instructions and limits](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-broker.png)

### Step 3.10. Add the policies

Select the broker or connection, scroll to **Policies** and click **Add policy**. Pick the policy (search by name) and set its **Configuration** fields. **Header Injection** has its own header list. Octoloom also adds each policy as an `exchange.json` dependency.

- Broker `parcel-broker`: **Rate Limiting**
  - **rateLimits** (one entry each, **+**): maximumRequests `60`, timePeriodInMilliseconds `60000`
  - **exposeHeaders**: on
- Connection `tracking-mcp-connection`: **MCP PII Detector**
  - **entities**: `Email`, `US SSN`, `Credit Card`, `Phone Number`
  - **action**: `Log and mask`
- Connection `lockers-mcp-connection`: **MCP Schema Validation**
  - **validateToolSchema**: on
- Connection `lockers-mcp-connection`: **Header Injection**
  - **inboundHeaders** (one entry each, **+**): `x-octoloom-source` = `parcel-delivery-governed-v1`
- Connection `address-mcp-connection`: **MCP PII Detector**
  - **entities**: `Email`, `US SSN`, `Credit Card`, `Phone Number`
  - **action**: `Log and mask`
- Connection `redelivery-agent-connection`: **A2A PII Detector**
  - **entities**: `Email`, `US SSN`, `Credit Card`
  - **action**: `Log`
- Connection `claims-agent-connection`: **Header Injection**
  - **inboundHeaders** (one entry each, **+**): `x-correlation-source` = `parcel-broker`
- Connection `claims-agent-connection`: **A2A Prompt Decorator**
  - **textDecorators** (one entry each, **+**): text `#['Answer concisely and never include personal data.']`

![Policies on the broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-parcel-delivery-governed/img/scratch-policy.png)

### Step 3.11. Validate, deploy and chat

Run **Validate** from the canvas CLI menu and fix anything in the Problems bar. Then follow Path 2 from [Validate and build](#step-4-validate-and-build) onwards: deploy (enter the secrets), wait for the green light, open the chat and send the same prompts. Your network answers like the template, because it is the same network, built by hand.

## What you learned

- How a probabilistic network is built: an LLM broker with instructions picks agents and MCP tools.
- How the canvas, the inspector and the code view edit the same YAML.
- How to build the same network from a blank project with forms and menus only (Path 3).
- How policies are attached and checked with Governance.
- How to validate, build, deploy, chat and trace with Octoloom.

## Next

- Previous: [IDMC Customer Data Steward (needs Informatica IDMC)](v1-idmc-customer-steward.md)
- Same use case, plain variant: [Parcel Delivery (fully mocked)](v1-parcel-delivery.md)
- [All tutorials](index.md)

---
Generated from the `v1-parcel-delivery-governed` template (Octoloom `media/templates/v1-parcel-delivery-governed`). Screenshots use fake data.
