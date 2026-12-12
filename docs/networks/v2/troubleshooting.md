<span class="ol-pill">Agent Networks · Deterministic</span>

# Troubleshooting: deterministic networks

<p class="lede">The errors we met while building, publishing, deploying, running and chatting with deterministic networks: what each one means and how to solve it. Look at the Problems bar and the "Agent Network CLI" output first: most errors are reported there with a fix before the CLI runs.</p>

## Build

| You see | What it means | How to solve it |
|---|---|---|
| **No authentication / build fails before it starts** | The CLI build needs credentials too. VS Code has no connected app, and the CLI has none of its own. | Connect Agent Fabric in Setup & Connect (connected app), then build again. |
| **no access to groupId '${organizationId}' (2001)** | `exchange.json` still has the placeholder instead of your org or business group id. | Build fills it in when Agent Fabric is connected. Otherwise set `groupId` (and `organizationId`) to your business group id; the Problems bar has a Fix. |
| **Cannot resolve reference openai of kind llm** | The MuleSoft org id of the LLM (or a policy) belongs to another control plane (US vs EU, …). | Change the MuleSoft org id in `exchange.json` and in the `namespace:` of `agent-network.yaml` to the one of your control plane. New projects do this for you. |
| **LLM connection needs inputFormat and authentication kinds (3060 / 3062)** | A v2 LLM connection with a non-API-key auth (OAuth, JWT) needs `inputFormat` and `authentication: [{kind}]` on the LLM metadata. | Set the **Input format** on the LLM. The pre-build fix adds the kinds for known platforms. |
| **Syntax error in a .agent file (one-line transition)** | `key: -> transition to …` on one line is not valid AgentScript. | Use the block form. The flow editor writes it for you, and the Problems bar marks the line. |
| **on_exit missing / path does not end in a reply** | Generator, sub-agent and orchestrator steps need `on_exit`, and every path must end in a Reply with a terminal state. | Add the missing `on_exit` or a final Reply. The flow editor shows the open path. |
| **AgentCapabilities has no stateTransitionHistory** | An A2A 1.0 card with a 0.3 field fails the CLI example validation. | Remove `stateTransitionHistory` from the card (switching the card protocol in Octoloom carries only valid fields). |
| **platform X does not match attribute x (publish 400)** | Exchange stores the MCP `metadata.platform` in lower case. | Write the platform in lower case. The Problems bar reports it. |
| **A date such as 2025-06-18 turns into a timestamp** | YAML 1.1 reads unquoted dates as timestamps (for example an MCP `protocolVersion`). | Quote the value. Octoloom quotes such values when it writes them. |
| **Cannot find module 'underscore' (ModuleLoadError)** | The CLI install is incomplete. | Repair the CLI in Setup & Connect → Tooling, or reinstall `anypoint-cli-v4`. |
| **Converting circular structure to JSON** | The CLI could not print its own error; usually a flag the installed plugin version does not support. | Update the agent-network plugin to the tested version (Setup & Connect → Tooling). |

## Publish

| You see | What it means | How to solve it |
|---|---|---|
| **Error while trying to publish … (2013, deployment aborted 3059)** | This version of the network (or one of its assets) is already in Exchange. | Raise the version in `exchange.json` and deploy again. |
| **Unpublish refused (2007)** | Anypoint does not unpublish an asset that still has deployed resources. | Undeploy the network (and anything deployed from this asset) first. |
| **Hard delete not allowed** | Exchange allows a hard delete only about 7 days after publishing. | Use a soft delete (deprecate), or wait. |
| **403 on publish or deploy** | A permission gap, not a project problem: the connected app or user lacks a role or scope. | Add the missing scope to the connected app ([Connected app](../../start/connected-app.md)) for the business group and environment. |

## Deploy

| You see | What it means | How to solve it |
|---|---|---|
| **Duplicated connection name (3055)** | Another project in the environment already has a connection with the same key to the same asset. | The pre-deploy check reports it; **Fix and deploy** renames the key (with every reference) to `<project>-<key>`. |
| **API instance already exists (409)** | Connection keys become API Manager instance ids, unique per environment. | Rename the connection key (prefix it with your project). |
| **GatewayApiLimitReached** | The gateway has no room for more APIs. | Deploy to another gateway, or remove networks you no longer need from this one. |
| **429 Too Many Requests, broker stage aborted** | API Manager rate limited the deploy: two deploys into one environment at once, or instances that were moved to another gateway. | Deploy one network at a time; keep a network's instances on the gateway you deploy to. |
| **Error while trying to apply policies (3025)** | The CLI applies policies to each connection's API Manager instance; one bad instance fails every broker stage. A wall of 3025 errors after changing the gateway or space usually means the deployment target is locked from the first deploy. | Look for the first 400 in the output. After changing the gateway or space, delete the deployment in Runtime Manager first, then deploy again. |
| **Deploy times out (3018) or seems to hang** | The CLI stopped waiting; the app is often created and starting anyway. | Check the status light / **Check status** and the Runtime Manager log before deploying again. |
| **Gateway STARTING (3075)** | The gateway was not ready yet. | Wait until it is running and deploy again. |

## Run locally

| You see | What it means | How to solve it |
|---|---|---|
| **unsafe content / unsafe path (1017)** | Run locally rejects projects under `/tmp` (on macOS a symlink to `/private/tmp`). | Move the project to a folder in your home directory. |
| **8518 on start** | `exchange.json` still has `${organizationId}`. | Connect Agent Fabric (Octoloom fills it in) or set the id by hand. |
| **Connection key too long (local gateway)** | The local gateway names a context `<key>-api-context`, 63 characters at most, so keys over 51 characters fail locally. | **Rename and run** shortens the key with every reference. Managed gateways accept the long key. |
| **An internal error occurred (LLM 401 placeholder key)** | A known CLI limitation: the local egress gateway gets a placeholder LLM key, so OpenAI answers 401. | Test LLM brokers on a managed gateway, or use an A²D LLM mock locally. See [Known limitations](../../about/limitations.md). |

## Chat

| You see | What it means | How to solve it |
|---|---|---|
| **503 Service Unavailable from a connection** | The connection's upstream cannot be reached from the gateway the network runs on, for example an internal `http://<gateway>:8082/` address from another space. | Use the asset's public upstream URL in the `exchange.json` variable default and deploy a new version. |
| **404 on the broker URL** | Wrong gateway URL (each gateway has its own domain), or the broker route is not applied yet. | Copy the URL from the deployment box; wait a minute after the deploy and try again. |
| **Unsupported A2A version (-32009)** | v2 brokers speak A2A 1.0 and reject 0.3 messages. | Octoloom retries with the other protocol; for your own clients, send A2A 1.0. |
| **upstream request timeout / OpenAI 504** | The gateway's upstream response timeout (often 15 s) is shorter than the LLM call. | Use a 60 s timeout on the gateway and a lower reasoning effort (`LOW`) on the broker. |
| **The broker stops at input-required** | The instructions make it wait for a confirmation the user never gives. | Say in the instructions which checks count as the authorization. |
| **401 No API key / Unauthorized** | The secret the connection needs is missing or wrong (for example after an app change that cleared the secure properties). | Set the secret again (Deploy form or exchange.json secret variable) and redeploy. |
| **MCP error -32602: Tool X not found** | The tool name declared in the network is not one the MCP server offers. | Pick the tool again from the live list in the inspector. |
| **MCP 405 Method Not Allowed** | The broker always calls `<connection url>/mcp`; the URL points at the host instead of the server. | Use the full server URL as the connection URL, with transport path `/mcp`. |
| **Request and Response of a call are empty in the Tracer** | The broker runs at the default log level (INFO), which does not log payloads. Calls that only discover tools or agents never have a request or response. | Deploy with `brokers:logging.level:DEBUG` in Deploy form → Deployment properties (test environments only), then chat again. Or, at INFO, add a Message Logging policy (`#[payload]`) to the MCP or agent connection: the chat then shows the bodies its gateway logged. |
| **The chat stays on Working and no answer comes** | The broker stopped without a final state, often because its LLM call failed, for example a model OpenAI has retired (`model_not_found`). | Open the Agent Network Tracer for the task and look at the LLM call and the runtime log; pick a current model (for example `gpt-5.6-terra` with reasoning effort `LOW`) and deploy again. |

---

**Still stuck?** Read the [Tips](tips.md), open the Agent Network Tracer on the failed chat, or report it with the feedback link in Octoloom.
