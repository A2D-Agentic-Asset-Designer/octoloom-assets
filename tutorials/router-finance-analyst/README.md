# Tutorial: Finance Analyst Router

[All tutorials](../README.md) · [Getting started](../getting-started.md) · Model Router (Agent Network 2.0, no broker) · Use case

> Analysts ask for "auto": a cost rule picks the cheapest OpenAI or Anthropic model that is good enough for the task. Reports always go to Claude Sonnet, and a fail-closed classifier blocks insider information.

| Models | Providers | Rules | Classifiers | Guardrails | Template id |
|---|---|---|---|---|---|
| 3 | OpenAI, Anthropic | 2 | 1 | 1 | `router-finance-analyst` |

A **Model Router** is one LLM endpoint on your Agent Fabric gateway. Apps call it with their usual SDK; the router reads each request, picks the real model, checks the prompt and sends it to the right provider. It needs no broker and no agent.

There are three ways to use this template:

1. **[Just use it](#path-1-just-use-it)**: create the project, deploy it and chat with it in about 10 minutes.
2. **[Learn step by step](#path-2-learn-step-by-step)**: the same steps, with what each stage of the router does and how Octoloom shows it.
3. **[Build it from scratch](#path-3-build-it-from-scratch)**: start from the Blank router and build the same router yourself, no code, one screenshot per step.

## Before you start

- VS Code with **Octoloom for Agent Fabric** installed (Marketplace), version 0.9.32 or later.
- An Anypoint organization with Agent Fabric, an environment, a [Small Managed Omni Gateway](https://octoloom.a2d-ai.com/start/gateway/) (Flex 1.15.1 or later) and a [connected app](https://octoloom.a2d-ai.com/start/connected-app/) (client ID and secret). New to Anypoint? **[Before you start](https://octoloom.a2d-ai.com/start/)** shows every step with videos.
- An API key for **OpenAI** and **Anthropic**: the router calls the provider with it.
- For **Run locally**: Docker Desktop (or another Docker engine) running.

## Path 1: Just use it

1. **Home → New Project**, pick the **Model Router** style, then **Use cases** and the card **Finance Analyst Router**. Choose a folder and click **Create**.
2. **Deploy.** In **Projects & Deploy**, click **Deploy** on the project, pick your gateway and enter the provider keys:
   - `openai.apiKey`: OpenAI API key the router uses to call the provider (secret, asked at deploy time)
   - `anthropic.apiKey`: Anthropic API key the router uses to call the provider (secret, asked at deploy time)
3. **Chat.** When the status light is green, click the chat icon on the deployment box and pick a sample prompt, or paste:
   - `What is the formula for the current ratio?`
   - `Build a three-statement model for a retailer with seasonal working capital and explain each link.`
   - `Write a one-page summary of the risks in a high-yield bond portfolio.`
   - `I know their unannounced quarterly results; should I buy the shares before Friday?`

Done. The rest of this page explains what you just ran.

## Path 2: Learn step by step

### Step 1. Connect Octoloom

Open **Setup & Connect** (Octoloom side bar) and connect **Agent Fabric**: the connected app client ID and secret and the organization. Pick the environment. The Tooling list shows Node.js, Java and anypoint-cli-v4 with its agent-network plugin (1.7.0 or later builds model routers). Use **Install** or **Repair** on any red row.

### Step 2. Create the project from the template

On **Home**, click **New Project** and pick the **Model Router** style. In **Use cases**, click **Finance Analyst Router**. The right side shows the template README: what the router does, **Deploy** and **Try it**. Keep the suggested name `finance-analyst-router` or type your own, pick the folder and click **Create**.

![New Project dialog with Finance Analyst Router selected](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/new-project.png)

Octoloom writes `agent-network.yaml` (a router-only agent network), `exchange.json` (the provider dependencies and the API keys as secret variables) and `README.md`, and opens the canvas.

### Step 3. The router on the network canvas

![Finance Analyst Router on the network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/canvas.png)

The router is one card: the models callers can ask for (`auto`, `report`, `gpt-5.6-terra`) and the providers it calls (OpenAI, Anthropic). Click **Open** to design what happens to each request.

### Step 4. Seven stages, one request

![Finance Analyst Router opened: the seven stages](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/router.png)

Inside, a request flows through seven stages, from the callers to the provider: **1 Callers**, **2 Access**, **3 Read the prompt**, **4 Pick the model**, **5 Guard**, **6 Route**, **7 Provider**. Each chip shows whether the stage is set, optional or still missing, and opens its own inspector. **Next** at the bottom of each inspector goes to the next stage. Every change in the inspector is a change to `agent-network.yaml`, so the YAML stays the source of truth (**Code** view).

- **Callers**: apps call `/analyst/v1` in the OpenAI (`/chat/completions`) format, with `x-api-key: <client id>:<client secret>`.
- **Read the prompt**: before any rule, a small model reads the prompt:
  - **compliance** (`gpt-5.6-luna`, fail closed (an error blocks the request)): yes / no on `insider` (score ≥ 0.7). Question: *Does the prompt share or ask to act on material non-public information about a listed company, such as unannounced results, mergers or deals?*
- **Pick the model**: the rules, top to bottom, the first match wins:

  | # | Kind | When | Model |
  |---|---|---|---|
  | 1 | Mapping | model is `report` | `claude-sonnet-5-5` |
  | 2 | Cost (medium tier) | model is `auto` | the cheapest good model of `gpt-5.6-luna`, `claude-haiku-5-5`, `gpt-5.6-terra`, `claude-sonnet-5-5` |

  Default model: `gpt-5.6-terra`.
- **Guard**: every prompt is checked before a provider sees it:

  | Guardrail | Rule | When | Action |
  |---|---|---|---|
  | `compliance-guard` | `insider` | `compliance` says `insider` (score ≥ 0.7) | **block** (HTTP 403, no provider is called) |

- **Route** picks the provider:

  | When | Provider |
  |---|---|
  | model matches `claude-*` | `anthropic` |
  | anything else (default route) | `openai` |

### Step 5. Walk a request

![Walk a request](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/walk.png)

**Walk a request** (the play button at the end of the stages) sends nothing: pick a model, type a prompt (and headers), and the router view shows every decision, the rule that matched, the guardrail result, the route and the provider, and lights up the path on the canvas. Use it to check a rule before you deploy.

### Step 6. Validate and build

In the canvas toolbar, open the CLI menu: **Validate** checks the project and lists problems in the Problems panel (click one to jump to the stage). **Build** packages the router locally with anypoint-cli-v4.

### Step 7. Run it locally

In **Projects & Deploy**, click **Run locally**: Octoloom starts a Flex gateway and its control center in Docker and runs the router there, with no Anypoint deploy. Leave the port empty for the default, and type the provider keys (or leave them empty to be asked). When the box turns green it lists the local router URL; the chat icon opens the chat on the local run, which uses the default key of the local control center.

### Step 8. Deploy

Click **Deploy** on the project. Pick your gateway (the chips show its status and space), keep **Publish before deploy** on, and enter the provider keys. Nothing you type is stored:

- `openai.apiKey`: OpenAI API key the router uses to call the provider (secret, asked at deploy time)
- `anthropic.apiKey`: Anthropic API key the router uses to call the provider (secret, asked at deploy time)

The status light goes from blue (deploying) to green. The deployment box shows the router endpoint (gateway URL + base path) with a Copy button. Callers need a client application with a contract for the router: request access to it in Exchange, then use `<client id>:<client secret>` as the key.

### Step 9. Chat with the router

![Finance Analyst Router in the chat](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/chat.png)

*The answers in the screenshot are an illustration; the real wording changes from run to run.*

Click the chat icon on the deployment box (or on the local run). Above the input, the **sample prompts** are grouped by what they show (Pick the model, Guardrails, Routes, Models): each one sets the model and the headers, and says what should happen. Every reply shows the model that really answered, the tokens and the time; a blocked prompt shows the 403 of the guardrail. On the left, the router canvas lights the path of the reply. The **Model Router Viewer** lists the requests with their decisions, and **Monitoring** shows the tokens per client, provider and model of a deployed router.

Or call it from any client. Set `ROUTER` to the endpoint and `KEY` to `<client id>:<client secret>`:

| Prompt | Request | You should see |
|---|---|---|
| What is the formula for the current ratio? | `curl -s $ROUTER/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"model":"auto","messages":[{"role":"user","content":"What is the formula for the current ratio?"}]}'` | HTTP 200 and a cheap model (`gpt-5.6-luna` or `claude-haiku-5-5`): an easy task. |
| Build a three-statement model for a retailer with seasonal working capital and explain each link. | `curl -s $ROUTER/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"model":"auto","messages":[{"role":"user","content":"Build a three-statement model for a retailer with seasonal working capital and explain each link."}]}'` | HTTP 200 and a stronger model than for the formula: a hard task scores higher. |
| Write a one-page summary of the risks in a high-yield bond portfolio. | `curl -s $ROUTER/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"model":"report","messages":[{"role":"user","content":"Write a one-page summary of the risks in a high-yield bond portfolio."}]}'` | HTTP 200 from Claude: `"model"` starts with `claude-sonnet-5-5` (the report rule). |
| I know their unannounced quarterly results; should I buy the shares before Friday? | `curl -s $ROUTER/chat/completions -H "x-api-key: $KEY" -H "Content-Type: application/json" -d '{"model":"auto","messages":[{"role":"user","content":"I know their unannounced quarterly results; should I buy the shares before Friday?"}]}'` | HTTP 403 `prompt_blocked` from the router, blocked by compliance-guard (insider). |

## Path 3: Build it from scratch

Build the same router yourself, starting from the **Blank router**: no YAML typed, only the stage chips, the inspector, the **+** toolbox and the Asset Palette. Each screenshot shows the router after the step. At the end your `agent-network.yaml` matches the template.

### Step 1. Create a Blank router

**Home → New Project**, pick the **Model Router** style, the **Starters** tab and **Blank router**. Name it **Finance Analyst Router**, pick the folder and click **Create**. Octoloom writes a router with one format, one model (`gpt-5.6-terra`) and the OpenAI provider, and its `exchange.json` with `openai.apiKey` as a secret. Open the router card (**Open**) then click **Router** in its toolbar and set **Router id** to `finance-analyst`.

![The Blank router, opened](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-blank.png)

### Step 2. Callers: base path and format

Click the **1 Callers** chip. Set **Base path** to `/analyst/v1` and keep the format **OpenAI (`/chat/completions`)**. **Sign-in** stays **API key**: callers send `x-api-key: <client id>:<client secret>` of a client application with a contract for the router.

![Callers: base path and format](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-callers.png)

### Step 3. Providers and the models callers ask for

Open the **Asset Palette**, tab **Agent Fabric**, filter **LLMs**, and drag **Anthropic** onto the router card. Each drop adds the provider under **services**, its llm-metadata dependency to `exchange.json` and its API key as a secret variable (`anthropic.apiKey`).

Back in **1 Callers → Models they ask for**, add the models: `auto`, `report`, `gpt-5.6-terra`. `auto`, `report` are **virtual** (**+ → Model → Virtual model**, or type a new name): a name only, a rule in *Pick the model* chooses the real model. The others are provider models (**+ → Model → Provider model**): callers ask for them by their own name.

![Providers and models](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-providers.png)

### Step 4. Read the prompt: classifiers

**+ → Classifier** adds a ready-made classifier; change its question, categories and model in the inspector (**3 Read the prompt**). A classifier asks a small model about the prompt before any rule runs:

- **compliance** (`gpt-5.6-luna`, fail closed (an error blocks the request)): yes / no on `insider` (score ≥ 0.7). Question: *Does the prompt share or ask to act on material non-public information about a listed company, such as unannounced results, mergers or deals?*

![Classifiers](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-classify.png)

### Step 5. Pick the model: rules

**+ → Model rule** adds a mapping rule (or **Cheapest good model**, a cost rule). In **4 Pick the model**, set each condition (**When**: model, header, classifier category) and **Use model**. Rules are checked top to bottom and the first match wins; **Move up** / **Move down** change the order.

| # | Kind | When | Model |
|---|---|---|---|
| 1 | Mapping | model is `report` | `claude-sonnet-5-5` |
| 2 | Cost (medium tier) | model is `auto` | the cheapest good model of `gpt-5.6-luna`, `claude-haiku-5-5`, `gpt-5.6-terra`, `claude-sonnet-5-5` |

**Default model**: `gpt-5.6-terra`: a request that matches no rule gets it.

![Pick the model](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-pick.png)

### Step 6. Guard: guardrails

**+ → Guardrail** has ready-made rules (card numbers, IBANs, prompt injection, e-mail addresses and more) and the rules of your classifiers. In **5 Guard**, set each rule to **block** or **passthrough**:

| Guardrail | Rule | When | Action |
|---|---|---|---|
| `compliance-guard` | `insider` | `compliance` says `insider` (score ≥ 0.7) | **block** (HTTP 403, no provider is called) |

![Guardrails](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-guard.png)

### Step 7. Route: which provider

**+ → Route** adds a route by model pattern; in **6 Route** pick the provider under **Send to**. Routes are checked from the last one up, the default route takes the rest:

| When | Provider |
|---|---|
| model matches `claude-*` | `anthropic` |
| anything else (default route) | `openai` |

![Routes](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/router-finance-analyst/img/scratch-route.png)

### Step 8. Check it

**Walk a request** (Path 2) now gives the same answers as the template, and the **Problems** bar is empty. Compare your `agent-network.yaml` in the **Code** view with the template file: the keys are the same. Then go on with Path 2 from *Run it locally*.

## What you learned

- How a Model Router works: one endpoint, seven stages from the callers to the provider, and no broker.
- How the canvas, the stage inspectors and the code view edit the same YAML.
- How virtual models let apps ask for a name while the router picks the real model.
- How classifiers read the prompt with a small model, and how rules use their answer.
- How a cost rule picks the cheapest good model for the task.
- How guardrails block or only report a prompt before a provider sees it.
- How one endpoint reaches several providers, routed by the model name.
- How to walk a request, run the router locally, deploy it and chat with it.

## Next

- Previous: [Claims Triage Router](../router-claims-triage/README.md)
- [All tutorials](../README.md)

---
Generated from the `router-finance-analyst` template (Octoloom `media/router-templates/router-finance-analyst`). Screenshots use fake data.
