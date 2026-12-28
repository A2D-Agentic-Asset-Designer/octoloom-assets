<span class="ol-pill">Model Routers</span>

# Model Routers

<p class="lede"><strong>One OpenAI-, Anthropic- or Gemini-compatible endpoint on your Omni Gateway for chatbots, coding assistants and agents: callers ask for a name such as `fast` or `smart`, the router picks the real model, guards the request and sends it to a provider.</strong> Change models, providers and rules in one place, without touching the clients, and keep prompts with sensitive data or prompt injection away from the models.</p>

!!! info "Where to find it"
    **New Project → Model Router** · open a router card on the network canvas · `modelRouters` in `agent-network.yaml`

!!! example "Watch: Model Routers: an introduction"
    One OpenAI-, Anthropic- or Gemini-compatible endpoint on your gateway: callers ask for a name, the router picks the model, guards it and sends it to a provider.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-intro.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-intro.mp4" aria-label="Model Routers: an introduction" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Design a Model Router"
    From New Project to the seven stages: models, access, classifiers, model rules, guardrails, routes and a second provider, and Walk a request.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-design.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-design.mp4" aria-label="Design a Model Router" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Run a Model Router locally"
    Build the router and run it on this machine with Docker, then check it answers.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-run-local.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-run-local.mp4" aria-label="Run a Model Router locally" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Chat with a local Model Router"
    Send prompts to the locally running router and see which model and provider answered each one.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-chat-local.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-chat-local.mp4" aria-label="Chat with a local Model Router" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Deploy a Model Router"
    Publish the router to Exchange and deploy it to your Omni Gateway.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-deploy.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-deploy.mp4" aria-label="Deploy a Model Router" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Chat with a deployed Model Router"
    Talk to the router on the platform, open the request and response of each call and compare the models it picked.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-chat-platform.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-model-router-chat-platform.mp4" aria-label="Chat with a deployed Model Router" style="width:100%;border-radius:8px"></video>

<figure markdown>
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-light.webp#only-light){ loading=lazy }
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-dark.webp#only-dark){ loading=lazy }
<figcaption>The Model Router view: the seven stages of the request path</figcaption>
</figure>

## How to use it

1. Open **New Project → Model Router** and start from a starter (Blank router, Virtual model, Cheapest good model, Guarded router) or a use case.

    <figure markdown>
    ![New Project → Model Router: starters and use cases](../assets/ui/new-project-router-light.webp#only-light){ loading=lazy }
    ![New Project → Model Router: starters and use cases](../assets/ui/new-project-router-dark.webp#only-dark){ loading=lazy }
    <figcaption>New Project → Model Router: starters and use cases</figcaption>
    </figure>

2. Open the router card: the **Model Router** view shows the request path in seven stages (Callers, Access, Read the prompt, Pick the model, Guard, Route, Provider). Select a stage card to edit it, or use **+** (the toolbox) to add a model, rule, classifier, guardrail, route or provider.

    <figure markdown>
    ![The toolbox: add a model, rule, classifier, guardrail, route or provider](../assets/ui/router-toolbox-light.webp#only-light){ loading=lazy }
    ![The toolbox: add a model, rule, classifier, guardrail, route or provider](../assets/ui/router-toolbox-dark.webp#only-dark){ loading=lazy }
    <figcaption>The toolbox: add a model, rule, classifier, guardrail, route or provider</figcaption>
    </figure>

    <figure markdown>
    ![A router project on the network canvas: the router, its models and providers](../assets/ui/network-v2-router-light.webp#only-light){ loading=lazy }
    ![A router project on the network canvas: the router, its models and providers](../assets/ui/network-v2-router-dark.webp#only-dark){ loading=lazy }
    <figcaption>A router project on the network canvas: the router, its models and providers</figcaption>
    </figure>

3. Click **Walk a request**: enter a model, headers and a prompt and see the path it takes and the answer the gateway would give. Nothing is called.

    <figure markdown>
    ![Walk a request: the path one request takes and the answer](../assets/ui/router-walk-light.webp#only-light){ loading=lazy }
    ![Walk a request: the path one request takes and the answer](../assets/ui/router-walk-dark.webp#only-dark){ loading=lazy }
    <figcaption>Walk a request: the path one request takes and the answer</figcaption>
    </figure>

4. In **Projects & Deploy**, click **Run locally** to start the router with Docker on this machine, or build, publish and deploy it to your gateway.

    <figure markdown>
    ![A Model Router running locally](../assets/ui/projects-local-router-light.webp#only-light){ loading=lazy }
    ![A Model Router running locally](../assets/ui/projects-local-router-dark.webp#only-dark){ loading=lazy }
    <figcaption>A Model Router running locally</figcaption>
    </figure>

5. Click **Chat** on the running or deployed router: send prompts, see which model and provider answered and open the request and response of each call.

    <figure markdown>
    ![Chat with a Model Router: which model and provider answered](../assets/ui/chat-router-light.webp#only-light){ loading=lazy }
    ![Chat with a Model Router: which model and provider answered](../assets/ui/chat-router-dark.webp#only-dark){ loading=lazy }
    <figcaption>Chat with a Model Router: which model and provider answered</figcaption>
    </figure>

    <figure markdown>
    ![The request and response of a router call](../assets/ui/chat-router-viewer-light.webp#only-light){ loading=lazy }
    ![The request and response of a router call](../assets/ui/chat-router-viewer-dark.webp#only-dark){ loading=lazy }
    <figcaption>The request and response of a router call</figcaption>
    </figure>

## In detail

A **Model Router** is one OpenAI-, Anthropic- or Gemini-compatible endpoint on your Omni Gateway for LLM clients: chatbots, coding assistants, agents. Callers ask for a name such as `fast`, `smart` or `auto`; the router reads the request, picks the real model, checks it with guardrails and sends it to a provider. It lives under `modelRouters` in `agent-network.yaml` (Agent Network 2.0), alone or beside brokers, and needs Agent Fabric CLI plugin 1.7.0 or later.

- **New Project → Model Router:** start from a **starter** (Blank router, Virtual model, Cheapest good model, Guarded router) or a **use case**: Support Desk (virtual models, a premium header rule, a card-number guardrail), Developer Copilot (a cost rule picks the cheapest good model), Clinic Notes (a fail-closed safety classifier and a record-number guardrail) Claims Triage (a classifier picks simple, complex or legal, and each gets its model), **Multi-Provider Router** (one OpenAI endpoint in front of OpenAI, Anthropic and Google Gemini: `fast`, `smart` and `long` go to a different provider each, `claude-*` and `gemini-*` models are routed by name), **Enterprise AI Gateway** (everything together: three providers, seven model rules, three classifiers for the kind of task, sensitive data and prompt injection, and three guardrails that block or report) and **Any-Client AI Gateway** (the OpenAI, Anthropic and Gemini formats on `/openai`, `/anthropic` and `/gemini`; the router translates each request for the provider of the model asked for). Each use case README lists the deploy steps and curl requests to try, with the answers you should see.
- **Router projects stand on their own:** a router project opens on the agent-network canvas with the router card, the **models** it can answer with and the **providers** they go to, wired like dependencies. Each model card says where it is used (*Used by* the routers, *Chosen by* the rules); **Open** jumps into the Model Router view at that card (with a switcher when the file has several routers). Drop an LLM from the Asset Palette on a router card to add it as a provider. **From Exchange** marks published routers as **Model Router**. A file with brokers and a router shows an info hint that separate projects are easier to deploy and share.
- **The Model Router view:** open the card to see the request path in seven fixed stages, left to right, in the order the gateway runs them: Callers, Access, Read the prompt, Pick the model, Guard, Route, Provider. Select a stage card to edit it without YAML: formats and basePath, identity groups and access rules, classifiers (choice or yes/no questions), mapping rules and cost rules (with a cost table that shows the pick), guardrails, routes and providers. Code shows the same file, with completion for every router key.
- **Design it visually:** the **+** button on the router canvas is the toolbox, the same add menu as on the network canvas. Pick a model, an access rule, a classifier, a model rule, a guardrail rule, a route or the provider; each lands on its stage card and opens it. A project that only holds routers is labelled **Model Router** in the header. There, **+** on the network canvas offers the router and LLM providers only (no brokers, agents or MCP servers). On the router canvas, two or more models sit in a **Models** frame and two or more guardrails in a **Guardrails** frame, joined by one line that forks to each guardrail. Each classifier stands just before the first card that reads it (next to the guardrails when only they ask it), level with the rows it feeds; one the model rules read stands under Callers. Lines go round cards instead of behind them.
- **Pick the model branches:** each model rule and Otherwise has its own port, wired to a model card that says which rules choose it. Drag from a port to a card to connect it, or drop on empty canvas for a menu of what fits. Drop an LLM from the Asset Palette to add it as a provider (with its exchange.json dependency and apiKey variable) and expose its models. **Walk a request** lights up the one path the request takes. **Minimize all** or one card at a time; it is kept per file.
- **Stage by stage:** the seven stage pills say what is set (check), what is optional and not set (dashed) and what the router still needs (warning); click one to open its form. Each form has **Back** and **Next**, so you can walk through the router in order. A blank router shows only the cards it needs (Callers, Route, Provider); the optional stages appear on the canvas once you add something to them.
- **Walk a request:** enter a model, headers and a prompt (and what a classifier would answer), and the view marks the stages the request passes and shows the answer: 200 with the model and provider, or the error the gateway would give (`403 prompt_blocked`, `403 model_access_denied`, `404 model_not_found`, `404 no_route`). Nothing is called.
- **Problems:** the canvas checks every router before you build (unknown classifiers or categories, duplicate or invalid basePaths, score values outside 0 to 1, missing provider variables or dependencies).
- **Deploy:** Build, Publish and Deploy work as for brokers. After a deploy the deployment box lists the router endpoint (gateway URL + basePath) with a Copy button. Callers of an `apikey` router send the header `x-api-key: <client id>:<client secret>` of an Exchange client application with a contract for the router (in every format: OpenAI, Anthropic and Gemini). Before the build, Deploy checks that the `groupId` of `exchange.json` is the connected organization: a copied project keeps the old one and the build answers 403; **Fix** sets it. A router project downloaded **From Exchange** that is already deployed shows its deployment box and chat icon like a broker. Routers work on the US and EU control planes: deploy, chat and Monitoring (tokens included) read each one's own hosts. MuleSoft publishes the providers under another organization in each one; New Project uses the connected one, and for a router made on the other control plane a Problems error offers the Fix.
- **Run locally:** Run locally works for router projects too (anypoint-cli agent-fabric plugin 1.7.0 or newer). Octoloom pulls `mulesoft/flex-gateway:latest` first when the cached image is older than Flex Gateway 1.15, which the router policies need. The Running locally box lists each router endpoint with Copy, the local **control center** (router traces and caller keys) and the chat icon; the chat uses the control center's default key when you saved none.
- **Chat with a router:** test a deployed or running router in the chat. Pick it under **Model routers** in the chat picker, or click the chat icon on the router row in Projects & Deploy. Prepared **routing prompts** (one per rule, guardrail, route and model) send the model and headers each path needs; the model picker sets the model for your own messages. Each reply shows the model that answered and whether it is the one the file expects. The agent network canvas on the left lights the router, model and provider of the reply, and the tabs **Network | Sequence | Declarative** show the canvas, the request as a sequence diagram and the router block (agent-network.yaml) with the lines of that path marked.
- **Model Router Viewer:** under the chat, in three columns like the Agent Network Tracer (resize by dragging, hide and show each side): on the left the requests of the chosen period, in the middle the router stages as a read-only canvas with the path of the selected reply lit and flowing like the Tracer's (Fit and **Minimize all** on the left of the canvas; click a minimized icon to open it again; a failed reply only as far as it got: a 401 stops at Access, a provider error marks the provider), and on the right the router's **Logs** (the gateway log lines of that request, as in the run-local terminal; Raw for the text), the **Request** as sent (without credentials) and the **Response**. A token strip counts the tokens of the **request**, the **session** and the whole **router**, for local runs and deployed routers. **Monitoring** shows the router's traffic over 1 hour to 30 days, interactive: requests, errors, latency and tokens over time per model or provider (hover for values), top models and providers, error codes and the share per provider. Local runs read the gateway log; deployed routers read Anypoint Monitoring plus its LLM monitoring for total, input and output tokens, tokens per provider and model, and fallbacks. A period picker (last 5 minutes to 7 days, as in the Agent Network Tracer) lists that period's requests; the newest lights the router on the left and the viewer. Deployed routers show the same decision log as a local run: Octoloom deploys model routers with the model policy's decision log on (setting `agentNetwork.modelRouters.decisionLog`, on by default; turn it off for production), and the viewer reads its lines from Anypoint Log Search.
- **Router sequence:** next to Network and YAML on the chat's left side, the selected request as a sequence diagram: Client, Inbound chain, Classifier, Prompt guard, Router policy, Outbound service and Provider, with opt boxes for the classifier calls and the guardrails. The path is lit, a failure is red, unreached steps are dimmed.
- **Ready-made guardrails:** + on the Guard card (or the toolbox) adds a tested set with its classifier: data protection, rollout (log only), secrets, contact data, prompt injection and harmful content. **+ Rule** on a guardrail adds one of 12 ready-made rules (card numbers, IBANs, social security numbers, cloud keys, private keys, API tokens, passwords, "ignore your instructions"; e-mail, phone, IP address and link reports) or blocks on any answer of the router's classifiers. Guardrails check every request of a router; to guard only some models, give them their own router.

## Buttons and components

The same text as the in-app **Explain** button (click the floating **i**, then the item).

### Model Router

One OpenAI-, Anthropic- or Gemini-compatible endpoint on your Omni Gateway for LLM clients (chatbots, coding assistants, agents). It decides which model answers each request and which provider it goes to: callers ask for a name such as fast, smart or auto, and the router reads the request, picks the real model, checks it with guardrails and routes it. A router lives under modelRouters in agent-network.yaml (Agent Network 2.0). A router project (New Project → Model Router) opens on the agent-network canvas: the router card, the models it can answer with and the providers they go to, wired like dependencies; Open (or a double-click) shows the Model Router view. A file that also has brokers still works (Problems suggests separate projects, which are easier to deploy and share). The Model Router view shows the request path in seven fixed stages, left to right (Callers, Access, Read the prompt, Pick the model, Guard, Route, Provider), because the gateway runs them in that order. Select a stage card to edit it without YAML; Code shows the same file.

**When to use it:** To give many clients one LLM endpoint, hide real model names behind virtual ones, pick the cheapest good model, keep some teams on some models, block unsafe prompts before a provider sees them, or switch providers without changing the clients. Needs Agent Fabric CLI plugin 1.7.0 or later.

<figure markdown>
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-light.webp#only-light){ loading=lazy }
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-dark.webp#only-dark){ loading=lazy }
<figcaption>The Model Router view: the seven stages of the request path</figcaption>
</figure>

**Examples and details:**

- New Project → Model Router: a starter (Blank, Virtual model, Cheapest good model, Guarded) or a use case (Support Desk, Developer Copilot, Clinic Notes, Claims Triage, Multi-Provider Router, Enterprise AI Gateway, Any-Client AI Gateway)
- Everything together: Enterprise AI Gateway has three providers, seven model rules (virtual models, a header rule, auto by the kind of task), three classifiers and three guardrails
- Several providers: Multi-Provider Router sends claude-* models to Anthropic, gemini-* to Gemini and the rest to OpenAI behind one OpenAI endpoint; Any-Client AI Gateway also speaks the Anthropic and Gemini formats (/openai, /anthropic, /gemini below the base path) and translates between them
- Several routers in one file: click the router name in the bar above the canvas to switch
- On the agent-network canvas each model card says where it is used (Used by: the routers, Chosen by: the rules); Open jumps into the router view at that model
- Drop an LLM from the Asset Palette on a router card (or anywhere in a router project): it becomes a provider of that router, with its exchange.json dependency and apiKey variable
- From Exchange downloads a published router project too; the list marks it Model Router
- Walk a request: model, headers and prompt in, the stages it passes and the model and provider it gets out, without calling anything
- After Deploy, the deployment box shows the router endpoint (gateway URL + basePath) with a Copy button; clients add /chat/completions (OpenAI), /messages (Anthropic) or /models (Gemini); a router with several formats puts its format prefix first (/openai/chat/completions). Anthropic SDK clients calling a Claude model use /v1/messages, which the router sends on to Anthropic unchanged
- Deploy checks that the groupId of exchange.json is the connected organization (a copied project keeps the old one, and the build answers 403): Fix sets it
- US and EU control planes: New Project writes the providers of the connected control plane; a router made on the other one gets a Problems error (the build would say provider not found) and Fix switches it to MuleSoft's organization there
- Callers of an apikey router send the header x-api-key: <client id>:<client secret> of an Exchange client application (every format)

??? note "In the file"

    ```yaml
    modelRouters:
      assistant:
        interface:
          format: openai
          basePath: /v1
          authentication: { kind: apikey }
          models: [{ id: fast }, { id: smart }]
        services:
          openai: { kind: llm, ref: { name: openai, namespace: <provider org> } }
        overrides:
          mappingRules:
            - when: { model: { ids: [fast] } }
              withModelId: gpt-5.6-luna
        routing:
          defaultRoute: { service: { ref: { name: openai } } }
    ```

### Request path

The seven stages a request passes in a Model Router, in the order the gateway runs them: 1 Callers (format, basePath, authentication, the models callers may ask for), 2 Access (which identity groups may use which models), 3 Read the prompt (classifiers), 4 Pick the model (mapping rules, cost rules, default model), 5 Guard (guardrails that block or pass), 6 Route (which provider serves the model) and 7 Provider. The stage of the selected card is highlighted. Each pill also says what is set: a check for a stage that is set, a dashed pill with a dash for an optional stage that is not set (a default applies), a warning for a stage the router still needs, and an error when the stage has a problem; hover a pill for the details and click it to open the stage. The form of every stage has Back and Next buttons, so you can go through the router stage by stage. Optional stages get a card on the canvas only once they hold something: a blank router shows Callers, Route and Provider. Pick the model is a branch: one port per rule and one for Otherwise, each wired to the model card it picks; the model cards lead on to the guardrails and the route.

**When to use it:** To read a router as a path from left to right, and to know where a rule belongs.

<figure markdown>
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-light.webp#only-light){ loading=lazy }
![The Model Router view: the seven stages of the request path](../assets/ui/router-view-dark.webp#only-dark){ loading=lazy }
<figcaption>The Model Router view: the seven stages of the request path</figcaption>
</figure>

**Examples and details:**

- Two or more models sit in a Models frame and two or more guardrails in a Guardrails frame: one line leaves the models frame and forks to each guardrail (every guardrail checks every request), instead of a line from every model to every guardrail
- A classifier stands just before the first card that reads it: one only the guardrails ask sits next to the guardrails, level with the rule rows it feeds, and the line from the models runs through a gap between the classifiers
- A classifier the model rules read stands under Callers (or Access), level with its rule rows; a line that would run behind a card goes round it
- Access is checked before any rewrite: a caller must be allowed the name it asked for
- Guardrails run after the model is picked and before the provider is called

### Add to the router

The + button on the router canvas, the same add menu as on the network canvas. It has one entry per stage: a Model the callers ask for (provider or virtual), an Access rule, a Classifier (kind of task, how hard, safety questions), a Model rule (mapping or cost rule), a Guardrail rule (card numbers, e-mail addresses, a classifier answer), a Route and the OpenAI provider. Each item is ready-made; it lands on its card, which opens so you can change it.

**When to use it:** To design a router visually, without writing YAML: start from a blank router and add the parts you need, stage by stage.

<figure markdown>
![The toolbox: add a model, rule, classifier, guardrail, route or provider](../assets/ui/router-toolbox-light.webp#only-light){ loading=lazy }
![The toolbox: add a model, rule, classifier, guardrail, route or provider](../assets/ui/router-toolbox-dark.webp#only-dark){ loading=lazy }
<figcaption>The toolbox: add a model, rule, classifier, guardrail, route or provider</figcaption>
</figure>

**Examples and details:**

- In a project that only holds model routers, + on the network canvas offers the router only (open it to add its parts) and the Asset Palette for LLM providers: brokers, agents and MCP servers belong in a Brokers project
- + → Model → Virtual model → fast, then + → Model rule → Virtual model → real model
- + → Guardrail → Block card numbers
- Drag a port onto a card to connect it: a rule port onto a model card picks that model, a route port onto a provider sends the route there, a classifier onto Pick the model, a guardrail or Route adds a rule that uses its answer
- Drop a wire on the empty canvas for a menu of what that port can connect to
- Drag an LLM provider from the Asset Palette (Agent Fabric tab) onto the canvas: it becomes a provider with its exchange.json dependency and API key variable, and its form offers its models
- Minimize all (or the icon of one card) turns the cards into icons; the choice is kept for the file

### Model card

A real model a request can end up with. On the agent-network canvas it is a card wired from the Models section of the router to the provider its route sends it to; Used by names the routers that use it (shared across routers, like a dependency). In the Model Router view it is drawn after Pick the model: each rule port of Pick the model is wired to the model it picks, Otherwise to the default model (or to the provider models callers ask for by name). The card lists the rules that lead to it. It is drawn from the rules, not a YAML entry of its own.

**When to use it:** To see at a glance which rule sends a request to which model, and to rewire a rule by dragging its port onto another model card.

**Examples and details:**

- rule 1 · model is fast → gpt-5.6-luna
- Walk a request lights only the rule, model and route the request takes
- Rename everywhere changes the model in every rule that picks it

### Callers

What clients see: the API format (openai, anthropic or gemini), the basePath that is part of the URL, the authentication (apikey, oauth or jwtValidation), how a caller identity is read, and the models a caller may ask for: virtual names (id) and real provider models (ref).

**When to use it:** To set the endpoint and the names clients use.

**Examples and details:**

- apikey: callers send <client id>:<client secret>
- Two routers in one network need two basePaths
- A virtual model such as fast needs a mapping rule or cost rule that turns it into a real model

### Access

Rules that allow identity groups to use some models. Identity groups are defined under context.identityGroups by claims of the caller token (name in a list). Without access rules every authenticated caller may use every exposed model.

**When to use it:** To keep a team on cheaper models, or to give one group the strongest model only.

**Examples and details:**

- Group interns: claim department in [intern] → models fast
- A request for a model the group may not use gets 403 model_access_denied

### Read the prompt

Classifiers: a small LLM call that reads the prompt before the model is picked. A classifier can ask one choice question (it picks the best of a few categories, for example simple, complex, legal) and any number of yes/no questions (each emits its own label, for example personal-data, when its probability reaches minScore). Mapping rules, cost rules, routes and guardrails read the answer with when.classification (classifier + category). A classifier card has one port, its answer: it feeds the cards that use it and is not a step of the request itself; its footer says who reads it (rules, guardrails) or Not used yet. failClosed: true rejects the request when the classifier fails (the call is unreachable or its answer is unusable); the default (false) fails open: the classifier gives no category, a warning is logged and the request goes on.

**When to use it:** When the model or a block depends on what the prompt is about.

**Examples and details:**

- One concern per classifier; reuse it across rules, each classifier is one LLM call per request
- failClosed on safety classifiers, fail open for cost optimisation

### Yes / no classifier

A classifier with predicate questions: every question (a label and its instructions) goes to the classifier model in one call, which gives each a probability from 0 to 1. Each question whose probability is at or above its minScore (default 0.5) emits its label as a category, so one prompt can match several labels, or none. A guardrail rule or a mapping rule matches on it with when.classification: classifier sensitive, category personal-data. The ready-made guardrails (Data protection, Prompt injection) add such a classifier with failClosed: true: when the classifier cannot answer, the request is rejected instead of passing unchecked.

**When to use it:** For safety and compliance checks that are independent of each other: personal data, legal advice, prompt injection, off-topic.

**Examples and details:**

- sensitive: personal-data (minScore 0.7) and legal-advice (0.7); the Data protection guardrail blocks the first and only reports the second
- Raise minScore to block less often, lower it to catch more
- One call per request answers all the questions of the classifier

??? note "In the file"

    ```yaml
    classifiers:
      sensitive:
        kind: chat
        configuration: { service: { ref: { name: openai } }, modelId: gpt-5.6-luna, failClosed: true }
        predicates:
          - label: personal-data
            instructions: Does the prompt contain personal data of a real person?
            minScore: 0.7
    ```

### Choice classifier

A classifier with a choice question: the classifier model picks the one category of a fixed list that fits the prompt best (each category has a label and a description). The label is emitted only when the winning probability reaches minScore (default 0, so there is always a winner). Mapping rules, cost rules and routes match on it with when.classification: classifier task, category code. A cost rule reads the score of a decision classifier to choose the cheapest good model.

**When to use it:** When exactly one answer is wanted: the kind of task, how hard it is, the department or language.

**Examples and details:**

- task: code, writing, analysis → a mapping rule per category
- Write a description for each category, the model reads it
- Add a category such as other so prompts that fit nothing don't land on a wrong one

### Pick the model

How the router turns the requested name into a real model: mapping rules (when → withModelId, first match wins), cost rules (a classifier rates the task and the cheapest target model whose score reaches the tier is picked; the cost table shows the pick for the prices and scores in the file) and the default model. The default model applies to every request no rule matches, also when the caller names an exposed model; leave it empty to let named models through as asked. The gateway reads a cost rule tier as a DataWeave expression, so the form writes #['medium'] for medium.

**When to use it:** To serve virtual names, choose by header or classification, or save cost.

**Examples and details:**

- when model ids [fast] → gpt-5.6-luna
- when header x-support-tier equals premium → gpt-5.6-sol
- Cost rule on auto, tier #['medium'], over three target models
- No default model: callers asking for claude-haiku-5-5 by name get it

### Guard

Guardrails check each request after the model is picked and before a provider sees it. A rule matches by classification (a classifier label with a minimum score) or by regex (Rust syntax, (?i) for any case), one of the two, never both. Every rule runs on every request; when several match, block wins: 403 prompt_blocked in the caller's format. Passthrough only logs the match. Ready-made guardrails (+ on the Guard card, or the toolbox) add a whole set with its classifier: data protection, rollout (log only), secrets, contact data, prompt injection and harmful content. + Rule on a guardrail adds one ready-made rule: block card numbers, IBANs, social security numbers, cloud keys, private keys, API tokens, passwords or "ignore your instructions"; report e-mail addresses, phone numbers, IP addresses or links (passthrough); or block on one answer of a classifier of the router (Block when sensitive says personal-data). A rule added twice gets a new name. A guardrail cannot target one model: it checks every request of the router. To guard only some models, put them in their own router (its own basePath) with its own guardrails.

**When to use it:** To stop prompt injection, card numbers, keys, personal data or other content from reaching a provider.

**Examples and details:**

- regex \b(?:\d[ -]?){13,16}\b blocks card numbers
- Data protection: personal data and keys blocked, legal advice logged (passthrough)
- Rollout: a new rule as passthrough first, read the matches in the log, then switch it to block
- when.model is an error: guardrails have no model condition

### Route

Which provider serves the picked model: routes are checked top to bottom (when model ids or patterns, headers), the default route catches the rest. A request no route matches and no default route covers gets 404 no_route.

**When to use it:** To send some models to another provider, or to split traffic by header.

**Examples and details:**

- when model patterns [claude-*] → anthropic
- defaultRoute → openai

### Provider

An LLM provider the router calls (services, kind llm): a public Agent Fabric provider asset such as openai, referenced with its organization as namespace, and the credential the router sends to it (an API key variable, asked at deploy time and never stored in files).

**When to use it:** To add or change the provider behind the router.

**Examples and details:**

- openai with apiKey ${openai.apiKey}
- Several providers: one service each (openai, anthropic, gemini), one apiKey variable each, and routes by model pattern (claude-* → anthropic)
- Match the credential header to the provider: OpenAI Authorization, Anthropic x-api-key, Gemini X-goog-api-key

### Walk a request

A dry run of one request through the router in Octoloom: enter the model, headers and prompt (and the category a classifier would return), and it marks the one path the request takes (the rule that matched, the model card, the route and the provider; the other wires fade), lists each step and shows the answer: 200 with the real model and provider, or the error the gateway would give (403 model_access_denied, 403 prompt_blocked, 404 model_not_found, 404 no_route). Nothing is called and nothing leaves your machine.

**When to use it:** Before you deploy, to check that each kind of request gets the model you expect.

<figure markdown>
![Walk a request: the path one request takes and the answer](../assets/ui/router-walk-light.webp#only-light){ loading=lazy }
![Walk a request: the path one request takes and the answer](../assets/ui/router-walk-dark.webp#only-dark){ loading=lazy }
<figcaption>Walk a request: the path one request takes and the answer</figcaption>
</figure>

**Examples and details:**

- fast → gpt-5.6-luna on openai
- A prompt with a card number → 403 prompt_blocked by the guardrail
- Close the banner to clear the marks

### Router declarative definition

The Declarative tab on the left of a model router chat (Network | Sequence | Declarative): the router block of agent-network.yaml, read-only, with the lines of the selected reply's path marked. The steps above it (rule, guardrail, route, provider) jump to their line. The path comes from the router log when there is one, otherwise from the file (simulated).

**When to use it:** To read the exact YAML that decided a reply.

**Examples and details:**

- Select a reply, open Declarative: the matched mapping rule and services.openai are marked
- Click the Route step to jump to routing.routes

### Chat with a model router

Test a deployed or locally running model router in the chat. Pick it under Model routers in the chat picker (or with the chat icon on its row in Projects & Deploy). The routing prompts are prepared from the router file: one per mapping or cost rule, guardrail and route, plus one per exposed model, each with the model and headers it sends and the answer the router should give. The model picker sets the model name sent with your own messages. Each reply shows the model that answered, whether it is the one the file expects, and the tokens used. The router API is stateless, so the whole conversation is sent with every turn.

**When to use it:** After a deploy or a local run, to check that each kind of request reaches the model you expect, or is blocked.

<figure markdown>
![Chat with a Model Router: which model and provider answered](../assets/ui/chat-router-light.webp#only-light){ loading=lazy }
![Chat with a Model Router: which model and provider answered](../assets/ui/chat-router-dark.webp#only-dark){ loading=lazy }
<figcaption>Chat with a Model Router: which model and provider answered</figcaption>
</figure>

**Examples and details:**

- Pick "fast" and ask how to reset a password: the reply says gpt-5.6-luna, as expected
- Sample prompts (chevron above the conversation) folds the prompt bar to one line and unfolds it again; the chat remembers it
- A prompt with a card number: 403 prompt_blocked from the guardrail, as expected
- Authentication (shield): an apikey router takes the header x-api-key: <client id>:<client secret> of an Exchange client application, in every format; a local run uses the default key of its local control center when nothing is saved
- The agent network canvas on the left lights the router, the model and the provider of the selected reply
- Run locally: the Running locally box lists each router endpoint, the local control center (router traces, caller keys) and the chat icon; Octoloom pulls mulesoft/flex-gateway:latest first when the cached image is older than 1.15

### Model Router Viewer

The panel under the chat of a model router. For the selected reply it shows the router stages as a read-only canvas (like the Agent Network Tracer) with the path the request took lit and flowing (as in the Tracer): the rule, the model, the guardrail, the route and the provider; Fit and Minimize all sit on the left of the canvas (click a minimized icon to open it); select a card to narrow the logs to it. The panel has three columns, like the Agent Network Tracer: on the left the requests of the chosen period (time, status, the model asked for → the model that answered and its provider; click one to show it), in the middle the canvas, on the right the tabs. Drag the line between two columns to resize them; the chevron in a column header hides it and the button above the canvas shows it again (widths and hidden columns are kept). On the right: Logs, the router lines of the gateway log for that request as in the run-local terminal or the gateway logs (time, stage, message; Raw shows the lines as written), Request (model, headers and body as sent, without credentials) and Response (the answer as the router gave it). Monitoring switches the panel to the traffic of the whole router. The token strip shows the tokens of the request, the session and the router. The classifiers are simulated from the prompt text, so the expected path is a dry run; the answer and the logs are the real ones. A failed reply lights the path only as far as the request got: a 401 (or a 403 that is not prompt_blocked) stops at Access, before the router ran; a provider error (for example 402, 429 or 500) marks the provider red.

**When to use it:** To see why a reply came from a model, or why the router answered with an error.

<figure markdown>
![The request and response of a router call](../assets/ui/chat-router-viewer-light.webp#only-light){ loading=lazy }
![The request and response of a router call](../assets/ui/chat-router-viewer-dark.webp#only-dark){ loading=lazy }
<figcaption>The request and response of a router call</figcaption>
</figure>

**Examples and details:**

- Last 5 minutes … Last 7 days (left column): lists the requests of that period; the newest one lights the router on the left and the viewer
- Reply 401 invalid client: only Callers and Access are lit, Access in red
- Deployed router: the Logs tab reads the same decision lines from Log Search, written because Octoloom deploys model routers with the decision log on (setting agentNetwork.modelRouters.decisionLog)
- Router answered gpt-5.6-sol as expected: the premium rule, the model card and openai are lit on the canvas
- Expected gpt-5.6-luna, router answered another model: the panel says the reply differs and why it can
- The router icon on a reply shows that turn in the viewer
- Local run: the Logs tab reads the gateway container log; deployed: the gateway logs of the router instance

### Router sequence

A tab on the left of a model router chat, between Network and Declarative (Network | Sequence | Declarative): the selected request as a sequence diagram. Lifelines: Client, Inbound chain (identity, model policy), Classifier (the classifier model, called through the service's outbound chain), Prompt guard, Router policy, Outbound service (wallet, model format, credential) and Provider. Messages in time order: the request in the caller's format, caller and model access, one call per classifier (opt box, when the router has classifiers), the overrides that choose the model, the guardrails (opt box, when it has guardrails; a block answers 403 prompt_blocked), route matching, budget check and translation, the provider call, token usage and the response in the caller's format. Lit green on the request's path, red where it failed, dimmed where it did not get to. Click a message for what the router decided there.

**When to use it:** To follow one request through the router's chains, or to see where a blocked or failed request stopped.

**Examples and details:**

- Card number in the prompt: the guard opt box ends with 403 prompt_blocked to the client, the rest is dimmed
- smart → claude-sonnet-5-5: the overrides step says mapping rule 2, the router step says route 1 to anthropic

### Tokens used

Token counts of a model router chat, shown above the conversation: this request (input and output tokens of the selected reply), this session (all replies of the conversation) and the whole router. For a local run the router total is every request in the gateway log since the run started, from any caller; for a deployed router it is every reply this chat got from the router, because Anypoint Monitoring has no token metric for other callers. The numbers come from the usage the provider returns with each answer; hover a number for input and output.

**When to use it:** To see what a prompt, a test session or a router costs in tokens.

**Examples and details:**

- Request 1,240 in / 310 out
- Session: 6 requests, 9,800 tokens
- New conversation starts a new session; the router total keeps counting

### Router Monitoring

The Monitoring tab of the Model Router Viewer: the traffic of the router over a time range (1 hour to 30 days). Cards for requests, errors, average latency and tokens; charts of requests, latency and tokens over time per model or provider (hover a point for its values); the top models and providers, the error codes and the share per provider. Local runs read the gateway container log, with tokens, models and providers per request. Deployed routers read Anypoint Monitoring for requests, errors, latency, policies and client applications, and its LLM monitoring (the LLM proxy page of API Manager) for total, input and output tokens, tokens per client, provider and model, and fallbacks. These are totals for the range, so a model or provider filter narrows the token cards only. The US and EU control planes both have the LLM monitoring (the EU one is read from its own host); where it does not answer (other control planes), the token cards say so.

**When to use it:** To see how a router behaves under real traffic: which models answer, how fast, how often a guardrail blocks, what it costs in tokens.

**Examples and details:**

- Last 24 hours: 1,200 requests, 2 % errors (403 prompt_blocked), 890 ms average
- Local run, tokens per provider: anthropic 60 %, openai 35 %, gemini 5 %
- Refresh reads the data again
