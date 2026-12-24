# Tutorial: Any-Client AI Gateway

[All tutorials](../README.md) · [Getting started](../getting-started.md) · Model Router (Agent Network 2.0, no broker) · Use case

> Apps built on the OpenAI, Anthropic or Gemini SDK share one gateway: each format has its own path, and the router translates every request to the provider of the model asked for.

| Models | Providers | Rules | Classifiers | Guardrails | Template id |
|---|---|---|---|---|---|
| 6 | OpenAI, Anthropic, Google Gemini | 2 | 0 | 0 | `router-any-client` |

A **Model Router** is one LLM endpoint on your Agent Fabric gateway. Apps call it with their usual SDK; the router reads each request, picks the real model, checks the prompt and sends it to the right provider. It needs no broker and no agent.

There are three ways to use this template:

1. **[Just use it](#path-1-just-use-it)**: create the project, deploy it and chat with it in about 10 minutes.
2. **[Learn step by step](#path-2-learn-step-by-step)**: the same steps, with what each stage of the router does and how Octoloom shows it.
3. **[Build it from scratch](#path-3-build-it-from-scratch)**: start from the Blank router and build the same router yourself, no code, one screenshot per step.

## Before you start

- VS Code with **Octoloom for Agent Fabric** installed (Marketplace), version 0.9.32 or later.
- An Anypoint organization with Agent Fabric, an environment, a [Small Managed Omni Gateway](https://octoloom.a2d-ai.com/start/gateway/) (Flex 1.15.1 or later) and a [connected app](https://octoloom.a2d-ai.com/start/connected-app/) (client ID and secret). New to Anypoint? **[Before you start](https://octoloom.a2d-ai.com/start/)** shows every step with videos.
- An API key for **OpenAI** and **Anthropic** and **Google Gemini**: the router calls the provider with it.
- For **Run locally**: Docker Desktop (or another Docker engine) running.

## Path 1: Just use it

1. **Home → New Project**, pick the **Model Router** style, then **Use cases** and the card **Any-Client AI Gateway**. Choose a folder and click **Create**.
2. **Deploy.** In **Projects & Deploy**, click **Deploy** on the project, pick your gateway and enter the provider keys:
   - `openai.apiKey`: OpenAI API key the router uses to call the provider (secret, asked at deploy time)
   - `anthropic.apiKey`: Anthropic API key the router uses to call the provider (secret, asked at deploy time)
   - `gemini.apiKey`: Google Gemini API key the router uses to call the provider (secret, asked at deploy time)
3. **Chat.** When the status light is green, click the chat icon on the deployment box and pick a sample prompt, or paste:
   - `Name three primary colours.`
   - `Say hello in Spanish.`
   - `Anthropic format: Name three primary colours.`
   - `Anthropic format: Name three primary colours.`
   - `Gemini format: Name three primary colours.`
   - `Gemini format: Name three primary colours.`

Done. The rest of this page explains what you just ran.

## Path 2: Learn step by step

### Step 1. Connect Octoloom

Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin (1.7.0 or later builds model routers). Use **Install** or **Repair** on any red row.

### Step 2. Create the project from the template

On **Home**, click **New Project** and pick the **Model Router** style. In **Use cases**, click **Any-Client AI Gateway**. The right side shows the template README: what the router does, **Deploy** and **Try it**. Keep the suggested name `any-client-gateway` or type your own, pick the folder and click **Create**.

![New Project dialog with Any-Client AI Gateway selected](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/new-project.png)

Octoloom writes `agent-network.yaml` (a router-only agent network), `exchange.json` (the provider dependencies and the API keys as secret variables) and `README.md`, and opens the canvas.

### Step 3. The router on the network canvas

![Any-Client AI Gateway on the network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/canvas.png)

The router is one card: the models callers can ask for (`default`, `gpt-5.6-terra`, `gpt-5.6-luna`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gemini-3.6-flash`) and the providers it calls (OpenAI, Anthropic, Google Gemini). Click **Open** to design what happens to each request.

### Step 4. Seven stages, one request

![Any-Client AI Gateway opened: the seven stages](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/router.png)

Inside, a request flows through seven stages, from the callers to the provider: **1 Callers**, **2 Access**, **3 Read the prompt**, **4 Pick the model**, **5 Guard**, **6 Route**, **7 Provider**. Each chip shows whether the stage is set, optional or still missing, and opens its own inspector. **Next** at the bottom of each inspector goes to the next stage. Every change in the inspector is a change to `agent-network.yaml`, so the YAML stays the source of truth (**Code** view).

- **Callers**: apps call `/gateway/v1` in 3 formats: OpenAI (`/chat/completions`) on `/openai`, Anthropic (`/messages`) on `/anthropic`, Gemini (`/models/<model>:generateContent`) on `/gemini`, with `x-api-key: <client id>:<client secret>`.
- **Pick the model**: the rules, top to bottom, the first match wins:

  | # | Kind | When | Model |
  |---|---|---|---|
  | 1 | Mapping | header `x-prefer` = `anthropic` and model is `default` | `claude-haiku-5-5` |
  | 2 | Mapping | model is `default` | `gpt-5.6-luna` |

  No default model: a request that matches no rule keeps the model it asked for.
- **Route** picks the provider:

  | When | Provider |
  |---|---|
  | model matches `claude-*` | `anthropic` |
  | model matches `gemini-*` | `gemini` |
  | anything else (default route) | `openai` |

### Step 5. Walk a request

![Walk a request](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/walk.png)

**Walk a request** (the play button at the end of the stages) sends nothing: pick a model, type a prompt (and headers), and the router view shows every decision, the rule that matched, the guardrail result, the route and the provider, and lights up the path on the canvas. Use it to check a rule before you deploy.

### Step 6. Validate and build

In the canvas toolbar, open the CLI menu: **Validate** checks the project and lists problems in the Problems panel (click one to jump to the stage). **Build** packages the router locally with anypoint-cli-v4.

### Step 7. Run it locally

In **Projects & Deploy**, click **Run locally**: Octoloom starts a Flex gateway and its control center in Docker and runs the router there, with no Anypoint deploy. Leave the port empty for the default, and type the provider keys (or leave them empty to be asked). When the box turns green it lists the local router URL; the chat icon opens the chat on the local run, which uses the default key of the local control center.

### Step 8. Deploy

Click **Deploy** on the project. Pick your gateway (the chips show its status and space), keep **Publish before deploy** on, and enter the provider keys. Nothing you type is stored:

- `openai.apiKey`: OpenAI API key the router uses to call the provider (secret, asked at deploy time)
- `anthropic.apiKey`: Anthropic API key the router uses to call the provider (secret, asked at deploy time)
- `gemini.apiKey`: Google Gemini API key the router uses to call the provider (secret, asked at deploy time)

The status light goes from blue (deploying) to green. The deployment box shows the router endpoint (gateway URL + base path) with a Copy button. Callers need a client application with a contract for the router: request access to it in Exchange, then use `<client id>:<client secret>` as the key.

### Step 9. Chat with the router

![Any-Client AI Gateway in the chat](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/chat.png)

*The answers in the screenshot are an illustration; the real wording changes from run to run.*

Click the chat icon on the deployment box (or on the local run). Above the input, the **sample prompts** are grouped by what they show (Pick the model, Guardrails, Routes, Models): each one sets the model and the headers, and says what should happen. Every reply shows the model that really answered, the tokens and the time; a blocked prompt shows the 403 of the guardrail. On the left, the router canvas lights the path of the reply. The **Model Router Viewer** lists the requests with their decisions, and **Monitoring** shows the tokens per client, provider and model of a deployed router.

Or call it from any client. Set `ROUTER` to the endpoint and `KEY` to `<client id>:<client secret>`:

| Prompt | Request | You should see |
|---|---|---|
| Name three primary colours. | `curl -s $ROUTER/openai/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"model":"claude-sonnet-5-5","messages":[{"role":"user","content":"Name three primary colours."}]}'` | HTTP 200 in the OpenAI format from Claude: an OpenAI client reaches Anthropic. |
| Say hello in Spanish. | `curl -s $ROUTER/openai/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -H "x-prefer: anthropic" -d '{"model":"default","messages":[{"role":"user","content":"Say hello in Spanish."}]}'` | HTTP 200, `"model"` starts with `claude-haiku-5-5` (the x-prefer rule). |
| Anthropic format: Name three primary colours. | `curl -s $ROUTER/anthropic/v1/messages -H "x-api-key: $KEY" -H "Content-Type: application/json" -H "anthropic-version: 2023-06-01" -d '{"model":"claude-sonnet-5-5","max_tokens":300,"messages":[{"role":"user","content":"Name three primary colours."}]}'` | HTTP 200 in the Anthropic format from Claude (sent on unchanged). |
| Anthropic format: Name three primary colours. | `curl -s $ROUTER/anthropic/messages -H "x-api-key: $KEY" -H "Content-Type: application/json" -H "anthropic-version: 2023-06-01" -d '{"model":"gpt-5.6-terra","max_tokens":300,"messages":[{"role":"user","content":"Name three primary colours."}]}'` | HTTP 200 in the Anthropic format from OpenAI: an Anthropic client reaches GPT. |
| Gemini format: Name three primary colours. | `curl -s $ROUTER/gemini/models/gpt-5.6-luna:generateContent -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"contents":[{"role":"user","parts":[{"text":"Name three primary colours."}]}]}'` | HTTP 200 in the Gemini format from OpenAI. |
| Gemini format: Name three primary colours. | `curl -s $ROUTER/gemini/models/gemini-3.6-flash:generateContent -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"contents":[{"role":"user","parts":[{"text":"Name three primary colours."}]}]}'` | HTTP 200 from Gemini. A Gemini key without credits answers HTTP 402 (Google: prepayment credits are depleted): add credits in Google AI Studio. |

## Path 3: Build it from scratch

Build the same router yourself, starting from the **Blank router**: no YAML typed, only the stage chips, the inspector, the **+** toolbox and the Asset Palette. Each screenshot shows the router after the step. At the end your `agent-network.yaml` matches the template.

### Step 1. Create a Blank router

**Home → New Project**, pick the **Model Router** style, the **Starters** tab and **Blank router**. Name it **Any-Client AI Gateway**, pick the folder and click **Create**. Octoloom writes a router with one format, one model (`gpt-5.6-terra`) and the OpenAI provider, and its `exchange.json` with `openai.apiKey` as a secret. Open the router card (**Open**) then click **Router** in its toolbar and set **Router id** to `any-client`.

![The Blank router, opened](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/scratch-blank.png)

### Step 2. Callers: base path and format

Click the **1 Callers** chip. Set **Base path** to `/gateway/v1`, and under **Formats** add OpenAI (`/chat/completions`) on `/openai`, Anthropic (`/messages`) on `/anthropic`, Gemini (`/models/<model>:generateContent`) on `/gemini`. **Sign-in** stays **API key**: callers send `x-api-key: <client id>:<client secret>` of a client application with a contract for the router.

![Callers: base path and format](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/scratch-callers.png)

### Step 3. Providers and the models callers ask for

Open the **Asset Palette**, tab **Agent Fabric**, filter **LLMs**, and drag **Anthropic**, **Google Gemini** onto the router card. Each drop adds the provider under **services**, its llm-metadata dependency to `exchange.json` and its API key as a secret variable (`anthropic.apiKey`, `gemini.apiKey`).

Back in **1 Callers → Models they ask for**, add the models: `default`, `gpt-5.6-terra`, `gpt-5.6-luna`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gemini-3.6-flash`. `default` is a **virtual** (**+ → Model → Virtual model**, or type a new name): a name only, a rule in *Pick the model* chooses the real model. The others are provider models (**+ → Model → Provider model**): callers ask for them by their own name.

![Providers and models](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/scratch-providers.png)

### Step 4. Pick the model: rules

**+ → Model rule** adds a mapping rule (or **Cheapest good model**, a cost rule). In **4 Pick the model**, set each condition (**When**: model, header, classifier category) and **Use model**. Rules are checked top to bottom and the first match wins; **Move up** / **Move down** change the order.

| # | Kind | When | Model |
|---|---|---|---|
| 1 | Mapping | header `x-prefer` = `anthropic` and model is `default` | `claude-haiku-5-5` |
| 2 | Mapping | model is `default` | `gpt-5.6-luna` |

No default model: a request that matches no rule keeps the model it asked for.

![Pick the model](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/scratch-pick.png)

### Step 5. Route: which provider

**+ → Route** adds a route by model pattern; in **6 Route** pick the provider under **Send to**. Routes are checked from the last one up, the default route takes the rest:

| When | Provider |
|---|---|
| model matches `claude-*` | `anthropic` |
| model matches `gemini-*` | `gemini` |
| anything else (default route) | `openai` |

![Routes](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-any-client/img/scratch-route.png)

### Step 6. Check it

**Walk a request** (Path 2) now gives the same answers as the template, and the **Problems** bar is empty. Compare your `agent-network.yaml` in the **Code** view with the template file: the keys are the same. Then go on with Path 2 from *Run it locally*.

## What you learned

- How a Model Router works: one endpoint, seven stages from the callers to the provider, and no broker.
- How the canvas, the stage inspectors and the code view edit the same YAML.
- How virtual models let apps ask for a name while the router picks the real model.
- How one endpoint reaches several providers, routed by the model name.
- How to walk a request, run the router locally, deploy it and chat with it.

## Next

- Previous: [Developer Copilot Router](../router-dev-copilot/README.md)
- Next: [Clinic Notes Router](../router-clinic-notes/README.md)
- [All tutorials](../README.md)

---
Generated from the `router-any-client` template (Octoloom `media/router-templates/router-any-client`). Screenshots use fake data.
