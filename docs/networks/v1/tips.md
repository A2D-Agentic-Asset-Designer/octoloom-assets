<span class="ol-pill">Agent Networks · Probabilistic</span>

# Tips: probabilistic networks

<p class="lede">Good practices with Octoloom that save builds, deploys and debugging, learned while building and testing the templates and tutorials.</p>

## Work with Octoloom

### Look at the Problems bar before every build

The Problems bar under the canvas lists what the agent-network CLI would reject at build or deploy time: missing references, keys that are too long, undeclared variables, an exchange.json `groupId` that is still `${organizationId}`, unused dependencies and more. Many entries have a **Fix** button. Open it after every change and keep it at zero errors: a clean Problems bar saves a build (about a minute) and a deploy (several minutes) that would fail anyway. The same findings are in VS Code *Problems* with a light bulb.

![network-problems-fix](../../assets/ui/network-problems-fix-light.webp#only-light){ loading=lazy }
![network-problems-fix](../../assets/ui/network-problems-fix-dark.webp#only-dark){ loading=lazy }

### Run Validate Project before Deploy

**Validate Project** (Projects & Deploy) runs the local checks, the governance rulesets you picked and, when Agent Fabric is connected, the pre-deploy checks against your environment, in one go. Its report says what Deploy would stop on, with the fix. See [Projects & Deploy](../../features/projects-deploy.md#validate-project).

### Use Explain when a field or a message is unclear

The floating **Explain** button opens the help for what you are looking at: what it is, when to use it, examples and a snippet. See [Explain anything](../../features/explain-anything.md).

### The YAML is the source of truth

The canvas and the forms write `agent-network.yaml`, `exchange.json` and the `.agent` files; nothing is hidden. You can open every file in the text editor or the Code view at any time, and commit them to Git. A change in the text shows on the canvas at once.

### Start from a template, then change it

Templates come with prefixed keys, working instructions, mocks and a README with *Deploy in 3 steps* and *Try it* prompts. They build and deploy as they are, so you start from something that works and change one thing at a time.

## Tooling

### Keep the tools on the tested versions

Setup & Connect → **Tooling** checks Node.js, Java, anypoint-cli-v4 and the agent-network plugin, and installs or repairs what is missing. The versions Octoloom is tested with are on [Tooling versions](../../about/tooling-versions.md). A CLI or plugin newer than the tested one usually works, but check the Tooling row first when a build fails in a way it did not before.

![setup-connect](../../assets/ui/setup-connect-light.webp#only-light){ loading=lazy }
![setup-connect](../../assets/ui/setup-connect-dark.webp#only-dark){ loading=lazy }

### A broken CLI install shows up as module errors

`Cannot find module 'underscore'` (or another `ModuleLoadError` with a `root: …plugin` line) means the CLI install is incomplete. It is a warning on its own, but governance commands fail until you reinstall the CLI (Setup & Connect → Tooling → Repair, or `npm install -g anypoint-cli-v4`).

### Reload the window after installing a test or new VSIX

VS Code keeps the old extension host running until you reload. After installing a VSIX with the same version number, run **Developer: Reload Window**, otherwise the old code keeps running.

## Connectivity

### One connected app for everything

Build, Publish, Deploy, Run locally, governance and the Tracer all use the connected app from Setup & Connect (passed to the CLI in its environment). Give that app the scopes for Exchange, API Manager, Runtime Manager, Gateway Manager and monitoring; see [Connected app](../../start/connected-app.md). Variables exported in a terminal don't reach VS Code started from the Dock.

### Test a connection before you deploy

The connection card in the inspector can test the upstream URL and its authentication (API key, OAuth client credentials, JWT). A failing test here is a failing chat later: fix the URL or the credentials first.

### Use the control plane of your org

MuleSoft's own Exchange org (policies, the `openai` LLM) differs between the US, EU and other control planes. New projects are rewritten for the control plane you are connected to. In a project copied from another control plane, change the MuleSoft org id in `exchange.json` **and** in `agent-network.yaml` (`namespace:`), else the build says *Cannot resolve reference openai of kind llm*.

## Business groups and environments

### Pick the business group and the environment first

Setup & Connect → Agent Fabric has a **business group** and an **environment** picker. Publish goes to the business group's Exchange, deploy goes to the environment. Pick both before you build: the `groupId` in `exchange.json` must be the business group you publish to.

![setup-connect-annot](../../assets/ui/setup-connect-annot-light.webp#only-light){ loading=lazy }
![setup-connect-annot](../../assets/ui/setup-connect-annot-dark.webp#only-dark){ loading=lazy }

### After switching the business group, check the groupId

When you switch to another business group, the pre-deploy check reports an `exchange.json` `groupId` that belongs to the other group, with a fix. A `groupId` still at `${organizationId}` is filled in for you before build, publish, deploy and Run locally.

### Connection keys are unique per environment

Connections become API Manager instances in the environment you deploy to, and their keys must be unique there. Two projects with the same connection key collide (*API instance already exists* / *Duplicated connection name*). Templates prefix their keys; keep a prefix of your own (for example the project name) when you copy a project. The pre-deploy check finds a collision and **Fix and deploy** renames the key with every reference.

### One deploy per environment at a time

A deploy updates many API Manager instances. Two deploys into the same environment at the same moment can be rate limited (HTTP 429), and the CLI then aborts the broker stage. Deploy one network after the other.

## Deployment

### Internal gateway addresses only work inside their own space

A connection URL like `http://<gateway>:8082/…` is the internal address of a Flex Gateway in a private space. It resolves only from gateways in the same private space. A network deployed to a gateway in a **shared space** (or another private space) gets `503 Service Unavailable` from its own connection. For an Exchange asset that another project deployed in a private space, use the asset's public upstream URL (the agent's or MCP server's own endpoint) in the `exchange.json` variable default instead.

### Each gateway has its own public URL

The public URL of a gateway in a shared space has a different domain from one in a private space. Octoloom reads it from Gateway Manager when you deploy; when you call a broker by hand, copy the URL from the deployment box (**Copy URL**) rather than building it from another gateway's name.

![deploy-auth](../../assets/ui/deploy-auth-light.webp#only-light){ loading=lazy }
![deploy-auth](../../assets/ui/deploy-auth-dark.webp#only-dark){ loading=lazy }

### Watch the gateway size

Every connection, broker and LLM of a network is an API on the gateway. A small gateway fills up after a few networks (*GatewayApiLimitReached*). Pick a gateway with room in the Deploy form, or remove networks you no longer need from it in Anypoint.

![deploy-form](../../assets/ui/deploy-form-light.webp#only-light){ loading=lazy }
![deploy-form](../../assets/ui/deploy-form-dark.webp#only-dark){ loading=lazy }

### Give the gateway enough upstream timeout

A broker that calls a reasoning LLM can need more than 15 seconds per call. Gateways with a 15 s upstream response timeout cut those calls (*upstream request timeout*, OpenAI 504). Use 60 s on gateways that run agent networks, and a low reasoning effort (`LOW`) for brokers that only route.

### A redeploy needs a new version

Deploy publishes the network to Exchange first. Exchange does not accept the same version twice, so a second deploy of a changed network needs a new version in `exchange.json` (Publish error *2013*). Octoloom offers the next version when the current one is already published.

### A deploy that looks stuck is usually still running

The CLI waits for the app to start. When it times out, the rollout is often applied anyway: look at the status light or **Check status** in Projects & Deploy, and at the Runtime Manager log, before deploying again.

### Deploy the services a broker uses first

At deploy time the broker checks that it can reach its connections. An MCP server or agent your own project implements must run before the broker is deployed, on a gateway the broker can reach.

### Name the connection of every Exchange dependency (v1)

In a probabilistic network, a broker link, tool or LLM to an asset from Exchange should say which connection it uses (`connection: ref: name: <your connection>`). Without it the CLI takes the first connection to that asset in the environment, often another project's on another gateway. Octoloom writes the name when you drop the asset from the palette, and the pre-deploy check adds it to older projects.

### Deploy with DEBUG logging to see request and response in the Tracer

At the default log level (INFO) a broker logs the path of a task but not what it sent and got back, so the **Request** and **Response** of a call in the Agent Network Tracer stay mostly empty. In the Deploy form, add `brokers:logging.level:DEBUG` under **Deployment properties** (key:value, comma-separated; it is passed as `--deployment-property`) and deploy. The broker then logs LLM requests and responses, tool input and output and the messages to and from agents. A v1 broker logs no LLM requests. DEBUG logs message contents: use it in test environments only, and deploy again without it to go back to INFO. See [Agent Network Tracer](../../features/agent-network-tracer.md).

## Design

### Keep v1 instructions short and give every tool a purpose

A probabilistic broker picks agents and tools from its instructions and their descriptions. Short instructions that say when to call which tool, and tool descriptions that say what they return, give steadier answers than a long prompt.

### Reasoning effort values are upper case

The CLI accepts `NONE`, `MINIMAL`, `LOW`, `MEDIUM` and `HIGH` in upper case for the OpenAI reasoning effort. Current OpenAI models (gpt-5.1 and later) reject `MINIMAL`; use `LOW`.

---

**Something went wrong?** See [Troubleshooting](troubleshooting.md).
