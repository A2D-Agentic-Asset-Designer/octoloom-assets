"""Tips and Troubleshooting for the Agent Networks section (octoloom#419).

Every entry is tagged with the network kinds it applies to: 'v1' (Probabilistic), 'v2' (Deterministic) or both.
Public site: generic hosts and names only (<gateway>, example.com, my-network), never org ids, keys or real hosts.
build_docs.py renders networks/<v>/tips.md and networks/<v>/troubleshooting.md from these lists.
"""

BOTH = ('v1', 'v2')

# Tips: (group, title, kinds, text, shot or None). Text is Markdown; `{up}` is the path back to docs/.
TIPS = [
    # ---- Work with Octoloom
    ('Work with Octoloom', 'Look at the Problems bar before every build', BOTH,
     'The Problems bar under the canvas lists what the agent-network CLI would reject at build or deploy time: '
     'missing references, keys that are too long, undeclared variables, an exchange.json `groupId` that is still '
     '`${organizationId}`, unused dependencies and more. Many entries have a **Fix** button. Open it after every change and '
     'keep it at zero errors: a clean Problems bar saves a build (about a minute) and a deploy (several minutes) that '
     'would fail anyway. The same findings are in VS Code *Problems* with a light bulb.', 'network-problems-fix'),
    ('Work with Octoloom', 'Run Validate Project before Deploy', BOTH,
     '**Validate Project** (Projects & Deploy) runs the local checks, the governance rulesets you picked and, when Agent '
     'Fabric is connected, the pre-deploy checks against your environment, in one go. Its report says what Deploy would '
     'stop on, with the fix. See [Projects & Deploy]({up}features/projects-deploy.md#validate-project).', None),
    ('Work with Octoloom', 'Use Explain when a field or a message is unclear', BOTH,
     'The floating **Explain** button opens the help for what you are looking at: what it is, when to use it, examples '
     'and a snippet. See [Explain anything]({up}features/explain-anything.md).', None),
    ('Work with Octoloom', 'The YAML is the source of truth', BOTH,
     'The canvas and the forms write `agent-network.yaml`, `exchange.json` and the `.agent` files; nothing is hidden. '
     'You can open every file in the text editor or the Code view at any time, and commit them to Git. A change in '
     'the text shows on the canvas at once.', None),
    ('Work with Octoloom', 'Start from a template, then change it', BOTH,
     'Templates come with prefixed keys, working instructions, mocks and a README with *Deploy in 3 steps* and *Try it* '
     'prompts. They build and deploy as they are, so you start from something that works and change one thing at a '
     'time.', None),
    # ---- Tooling
    ('Tooling', 'Keep the tools on the tested versions', BOTH,
     'Setup & Connect → **Tooling** checks Node.js, Java, anypoint-cli-v4 and the agent-network plugin, and installs or '
     'repairs what is missing. The versions Octoloom is tested with are on [Tooling versions]({up}about/tooling-versions.md). '
     'A CLI or plugin newer than the tested one usually works, but check the Tooling row first when a build fails in a '
     'way it did not before.', 'setup-connect'),
    ('Tooling', 'A broken CLI install shows up as module errors', BOTH,
     '`Cannot find module \'underscore\'` (or another `ModuleLoadError` with a `root: …plugin` line) means the CLI install '
     'is incomplete. It is a warning on its own, but governance commands fail until you reinstall the CLI '
     '(Setup & Connect → Tooling → Repair, or `npm install -g anypoint-cli-v4`).', None),
    ('Tooling', 'Reload the window after installing a test or new VSIX', BOTH,
     'VS Code keeps the old extension host running until you reload. After installing a VSIX with the same version '
     'number, run **Developer: Reload Window**, otherwise the old code keeps running.', None),
    # ---- Connectivity
    ('Connectivity', 'One connected app for everything', BOTH,
     'Build, Publish, Deploy, Run locally, governance and the Tracer all use the connected app from Setup & Connect '
     '(passed to the CLI in its environment). Give that app the scopes for Exchange, API Manager, Runtime Manager, '
     'Gateway Manager and monitoring; see [Connected app]({up}start/connected-app.md). Variables exported in a terminal '
     'don\'t reach VS Code started from the Dock.', None),
    ('Connectivity', 'Test a connection before you deploy', BOTH,
     'The connection card in the inspector can test the upstream URL and its authentication (API key, OAuth client '
     'credentials, JWT). A failing test here is a failing chat later: fix the URL or the credentials first.', None),
    ('Connectivity', 'Use the control plane of your org', BOTH,
     'MuleSoft\'s own Exchange org (policies, the `openai` LLM) differs between the US, EU and other control planes. '
     'New projects are rewritten for the control plane you are connected to. In a project copied from another control '
     'plane, change the MuleSoft org id in `exchange.json` **and** in `agent-network.yaml` (`namespace:`), else the '
     'build says *Cannot resolve reference openai of kind llm*.', None),
    # ---- Business groups and environments
    ('Business groups and environments', 'Pick the business group and the environment first', BOTH,
     'Setup & Connect → Agent Fabric has a **business group** and an **environment** picker. Publish goes to the '
     'business group\'s Exchange, deploy goes to the environment. Pick both before you build: the `groupId` in '
     '`exchange.json` must be the business group you publish to.', 'setup-connect-annot'),
    ('Business groups and environments', 'After switching the business group, check the groupId', BOTH,
     'When you switch to another business group, the pre-deploy check reports an `exchange.json` `groupId` that belongs '
     'to the other group, with a fix. A `groupId` still at `${organizationId}` is filled in for you before build, '
     'publish, deploy and Run locally.', None),
    ('Business groups and environments', 'Connection keys are unique per environment', BOTH,
     'Connections become API Manager instances in the environment you deploy to, and their keys must be unique there. '
     'Two projects with the same connection key collide (*API instance already exists* / *Duplicated connection name*). '
     'Templates prefix their keys; keep a prefix of your own (for example the project name) when you copy a project. '
     'The pre-deploy check finds a collision and **Fix and deploy** renames the key with every reference.', None),
    ('Business groups and environments', 'One deploy per environment at a time', BOTH,
     'A deploy updates many API Manager instances. Two deploys into the same environment at the same moment can be '
     'rate limited (HTTP 429), and the CLI then aborts the broker stage. Deploy one network after the other.', None),
    # ---- Deployment
    ('Deployment', 'Internal gateway addresses only work inside their own space', BOTH,
     'A connection URL like `http://<gateway>:8082/…` is the internal address of a Flex Gateway in a private space. It '
     'resolves only from gateways in the same private space. A network deployed to a gateway in a **shared space** (or '
     'another private space) gets `503 Service Unavailable` from its own connection. For an Exchange asset that another '
     'project deployed in a private space, use the asset\'s public upstream URL (the agent\'s or MCP server\'s own '
     'endpoint) in the `exchange.json` variable default instead.', None),
    ('Deployment', 'Each gateway has its own public URL', BOTH,
     'The public URL of a gateway in a shared space has a different domain from one in a private space. Octoloom reads '
     'it from Gateway Manager when you deploy; when you call a broker by hand, copy the URL from the deployment box '
     '(**Copy URL**) rather than building it from another gateway\'s name.', 'deploy-auth'),
    ('Deployment', 'Watch the gateway size', BOTH,
     'Every connection, broker and LLM of a network is an API on the gateway. A small gateway fills up after a few '
     'networks (*GatewayApiLimitReached*). Pick a gateway with room in the Deploy form, or remove networks you no longer '
     'need from it in Anypoint.', 'deploy-form'),
    ('Deployment', 'Give the gateway enough upstream timeout', BOTH,
     'A broker that calls a reasoning LLM can need more than 15 seconds per call. Gateways with a 15 s upstream '
     'response timeout cut those calls (*upstream request timeout*, OpenAI 504). Use 60 s on gateways that run agent '
     'networks, and a low reasoning effort (`LOW`) for brokers that only route.', None),
    ('Deployment', 'A redeploy needs a new version', BOTH,
     'Deploy publishes the network to Exchange first. Exchange does not accept the same version twice, so a second '
     'deploy of a changed network needs a new version in `exchange.json` (Publish error *2013*). Octoloom offers the '
     'next version when the current one is already published.', None),
    ('Deployment', 'A deploy that looks stuck is usually still running', BOTH,
     'The CLI waits for the app to start. When it times out, the rollout is often applied anyway: look at the status '
     'light or **Check status** in Projects & Deploy, and at the Runtime Manager log, before deploying again.', None),
    ('Deployment', 'Deploy the services a broker uses first', BOTH,
     'At deploy time the broker checks that it can reach its connections. An MCP server or agent your own project '
     'implements must run before the broker is deployed, on a gateway the broker can reach.', None),
    ('Deployment', 'Name the connection of every Exchange dependency (v1)', ('v1',),
     'In a probabilistic network, a broker link, tool or LLM to an asset from Exchange should say which connection it '
     'uses (`connection: ref: name: <your connection>`). Without it the CLI takes the first connection to that asset '
     'in the environment, often another project\'s on another gateway. Octoloom writes the name when you drop the '
     'asset from the palette, and the pre-deploy check adds it to older projects.', None),
    ('Deployment', 'Deploy with DEBUG logging to see request and response in the Tracer', ('v2',),
     'At the default log level (INFO) a broker logs the path of a task but not what it sent and got back, so the '
     '**Request** and **Response** of a call in the Agent Network Tracer stay mostly empty. In the Deploy form, add '
     '`brokers:logging.level:DEBUG` under **Deployment properties** (key:value, comma-separated; it is passed as '
     '`--deployment-property`) and deploy. The broker then logs LLM requests and responses, tool input and output and '
     'the messages to and from agents. A tool call without a log line shows the arguments the broker stored for it, and a '
     '**Message Logging** policy on a connection adds the bodies its gateway logged (*logged by the gateway*), at INFO too. '
     'DEBUG logs message contents: use it in test '
     'environments only, and deploy again without it to go back to INFO. See '
     '[Agent Network Tracer]({up}features/agent-network-tracer.md).', None),
    ('Deployment', 'A v1 broker logs the same at every log level', ('v1',),
     'A probabilistic broker logs the input and output of its tools and the messages it sends to agents at the '
     'default log level (INFO), and never logs its LLM requests and responses. `brokers:logging.level:DEBUG` adds '
     'nothing to that, and Agent Fabric accepts no other logging property for a broker, so there is no need to deploy '
     'a v1 broker with DEBUG. To see the bodies an MCP server or an agent receives, add a **Message Logging** policy '
     'with the message `#[payload]` to that connection: its gateway then logs every request and response it passes. See '
     '[Agent Network Tracer]({up}features/agent-network-tracer.md).', None),
    # ---- Design
    ('Design', 'Keep v1 instructions short and give every tool a purpose', ('v1',),
     'A probabilistic broker picks agents and tools from its instructions and their descriptions. Short instructions '
     'that say when to call which tool, and tool descriptions that say what they return, give steadier answers than a '
     'long prompt.', None),
    ('Design', 'Every v2 flow path ends in a reply with a final state', ('v2',),
     'In a deterministic flow, generators, sub-agents and orchestrators need `on_exit`, and every path must end in a '
     '**Reply** with a terminal state (completed, failed, canceled). A path that ends without one is a build error.', None),
    ('Design', 'Put progress replies on long v2 steps', ('v2',),
     'A **Reply** with task state *working* before a slow step shows the user what happens next in the chat (for '
     'example *Checking stock with the Inventory MCP...*).', None),
    ('Design', 'Reasoning effort values are upper case', BOTH,
     'The CLI accepts `NONE`, `MINIMAL`, `LOW`, `MEDIUM` and `HIGH` in upper case for the OpenAI reasoning effort. Current OpenAI models (gpt-5.1 and later) reject `MINIMAL`; use `LOW`.', None),
]

# Troubleshooting: (group, message, kinds, meaning, fix).
TROUBLE = [
    # ---- Build
    ('Build', 'No authentication / build fails before it starts', BOTH,
     'The CLI build needs credentials too. VS Code has no connected app, and the CLI has none of its own.',
     'Connect Agent Fabric in Setup & Connect (connected app), then build again.'),
    ('Build', 'no access to groupId \'${organizationId}\' (2001)', BOTH,
     '`exchange.json` still has the placeholder instead of your org or business group id.',
     'Build fills it in when Agent Fabric is connected. Otherwise set `groupId` (and `organizationId`) to your business group id; the Problems bar has a Fix.'),
    ('Build', 'Cannot resolve reference openai of kind llm', BOTH,
     'The MuleSoft org id of the LLM (or a policy) belongs to another control plane (US vs EU, …).',
     'Change the MuleSoft org id in `exchange.json` and in the `namespace:` of `agent-network.yaml` to the one of your control plane. New projects do this for you.'),
    ('Build', 'LLM with an input format rejected (3061)', ('v1',),
     'Probabilistic brokers do not accept an LLM whose metadata has an `inputFormat`.',
     'Use an LLM without an input format (the MuleSoft `openai` LLM or your own) for v1 brokers.'),
    ('Build', 'LLM connection needs inputFormat and authentication kinds (3060 / 3062)', ('v2',),
     'A v2 LLM connection with a non-API-key auth (OAuth, JWT) needs `inputFormat` and `authentication: [{kind}]` on the LLM metadata.',
     'Set the **Input format** on the LLM. The pre-build fix adds the kinds for known platforms.'),
    ('Build', 'Syntax error in a .agent file (one-line transition)', ('v2',),
     '`key: -> transition to …` on one line is not valid AgentScript.',
     'Use the block form. The flow editor writes it for you, and the Problems bar marks the line.'),
    ('Build', 'on_exit missing / path does not end in a reply', ('v2',),
     'Generator, sub-agent and orchestrator steps need `on_exit`, and every path must end in a Reply with a terminal state.',
     'Add the missing `on_exit` or a final Reply. The flow editor shows the open path.'),
    ('Build', 'AgentCapabilities has no stateTransitionHistory', ('v2',),
     'An A2A 1.0 card with a 0.3 field fails the CLI example validation.',
     'Remove `stateTransitionHistory` from the card (switching the card protocol in Octoloom carries only valid fields).'),
    ('Build', 'platform X does not match attribute x (publish 400)', BOTH,
     'Exchange stores the MCP `metadata.platform` in lower case.',
     'Write the platform in lower case. The Problems bar reports it.'),
    ('Build', 'A date such as 2025-06-18 turns into a timestamp', BOTH,
     'YAML 1.1 reads unquoted dates as timestamps (for example an MCP `protocolVersion`).',
     'Quote the value. Octoloom quotes such values when it writes them.'),
    ('Build', 'Cannot find module \'underscore\' (ModuleLoadError)', BOTH,
     'The CLI install is incomplete.', 'Repair the CLI in Setup & Connect → Tooling, or reinstall `anypoint-cli-v4`.'),
    ('Build', 'Converting circular structure to JSON', BOTH,
     'The CLI could not print its own error; usually a flag the installed plugin version does not support.',
     'Update the agent-network plugin to the tested version (Setup & Connect → Tooling).'),
    # ---- Publish
    ('Publish', 'Error while trying to publish … (2013, deployment aborted 3059)', BOTH,
     'This version of the network (or one of its assets) is already in Exchange.',
     'Raise the version in `exchange.json` and deploy again.'),
    ('Publish', 'Unpublish refused (2007)', BOTH,
     'Anypoint does not unpublish an asset that still has deployed resources.',
     'Undeploy the network (and anything deployed from this asset) first.'),
    ('Publish', 'Hard delete not allowed', BOTH,
     'Exchange allows a hard delete only about 7 days after publishing.', 'Use a soft delete (deprecate), or wait.'),
    ('Publish', '403 on publish or deploy', BOTH,
     'A permission gap, not a project problem: the connected app or user lacks a role or scope.',
     'Add the missing scope to the connected app ([Connected app]({up}start/connected-app.md)) for the business group and environment.'),
    # ---- Deploy
    ('Deploy', 'Duplicated connection name (3055)', BOTH,
     'Another project in the environment already has a connection with the same key to the same asset.',
     'The pre-deploy check reports it; **Fix and deploy** renames the key (with every reference) to `<project>-<key>`.'),
    ('Deploy', 'API instance already exists (409)', BOTH,
     'Connection keys become API Manager instance ids, unique per environment.', 'Rename the connection key (prefix it with your project).'),
    ('Deploy', 'GatewayApiLimitReached', BOTH,
     'The gateway has no room for more APIs.', 'Deploy to another gateway, or remove networks you no longer need from this one.'),
    ('Deploy', '429 Too Many Requests, broker stage aborted', BOTH,
     'API Manager rate limited the deploy: two deploys into one environment at once, or instances that were moved to another gateway.',
     'Deploy one network at a time; keep a network\'s instances on the gateway you deploy to.'),
    ('Deploy', 'Error while trying to apply policies (3025)', BOTH,
     'The CLI applies policies to each connection\'s API Manager instance; one bad instance fails every broker stage. '
     'A wall of 3025 errors after changing the gateway or space usually means the deployment target is locked from the first deploy.',
     'Look for the first 400 in the output. After changing the gateway or space, delete the deployment in Runtime Manager first, then deploy again.'),
    ('Deploy', 'Deploy times out (3018) or seems to hang', BOTH,
     'The CLI stopped waiting; the app is often created and starting anyway.',
     'Check the status light / **Check status** and the Runtime Manager log before deploying again.'),
    ('Deploy', 'Gateway STARTING (3075)', BOTH, 'The gateway was not ready yet.', 'Wait until it is running and deploy again.'),
    ('Deploy', 'Multiple egress APIs found … selecting the first one', ('v1',),
     'The broker link, tool or LLM does not name its connection, and several connections to that asset exist in the environment. '
     'The broker may be wired to another project\'s connection.',
     'Name the connection (`connection: ref: name:`). The pre-deploy check reports it and **Fix and deploy** adds the name.'),
    # ---- Run locally
    ('Run locally', 'unsafe content / unsafe path (1017)', BOTH,
     'Run locally rejects projects under `/tmp` (on macOS a symlink to `/private/tmp`).', 'Move the project to a folder in your home directory.'),
    ('Run locally', '8518 on start', BOTH,
     '`exchange.json` still has `${organizationId}`.', 'Connect Agent Fabric (Octoloom fills it in) or set the id by hand.'),
    ('Run locally', 'Connection key too long (local gateway)', BOTH,
     'The local gateway names a context `<key>-api-context`, 63 characters at most, so keys over 51 characters fail locally.',
     '**Rename and run** shortens the key with every reference. Managed gateways accept the long key.'),
    ('Run locally', 'An internal error occurred (LLM 401 placeholder key)', BOTH,
     'A known CLI limitation: the local egress gateway gets a placeholder LLM key, so OpenAI answers 401.',
     'Test LLM brokers on a managed gateway, or use an A²D LLM mock locally. See [Known limitations]({up}about/limitations.md).'),
    # ---- Chat
    ('Chat', 'Client failed to initialize by explicit API call (-32603)', ('v1',),
     'The broker could not reach one of its agents or MCP servers when the chat started. The runtime log says which one: '
     '*Agent card not found* (wrong connection, see *Multiple egress APIs* above), *503* (the upstream is not reachable from this gateway) or *401* (credentials).',
     'Open the Tracer or the runtime log, find the connection, then name it, fix its URL (see Tips → internal gateway addresses) or its credentials.'),
    ('Chat', '503 Service Unavailable from a connection', BOTH,
     'The connection\'s upstream cannot be reached from the gateway the network runs on, for example an internal `http://<gateway>:8082/` address from another space.',
     'Use the asset\'s public upstream URL in the `exchange.json` variable default and deploy a new version.'),
    ('Chat', '404 on the broker URL', BOTH,
     'Wrong gateway URL (each gateway has its own domain), or the broker route is not applied yet.',
     'Copy the URL from the deployment box; wait a minute after the deploy and try again.'),
    ('Chat', 'Unsupported A2A version (-32009)', ('v2',),
     'v2 brokers speak A2A 1.0 and reject 0.3 messages.', 'Octoloom retries with the other protocol; for your own clients, send A2A 1.0.'),
    ('Chat', 'Connection reset / 503 upstream connect error with a numeric id', ('v1',),
     'The v1 runtime resets the connection when the JSON-RPC `id` is a number above 2^31-1.', 'Send the id as a string (Octoloom does).'),
    ('Chat', 'upstream request timeout / OpenAI 504', BOTH,
     'The gateway\'s upstream response timeout (often 15 s) is shorter than the LLM call.',
     'Use a 60 s timeout on the gateway and a lower reasoning effort (`LOW`) on the broker.'),
    ('Chat', 'max iterations reached', ('v1',),
     'The broker kept calling tools without reaching an answer.', 'Tell it in the instructions to call each tool once, or raise `maxNumberOfLoops`.'),
    ('Chat', 'The broker stops at input-required', BOTH,
     'The instructions make it wait for a confirmation the user never gives.', 'Say in the instructions which checks count as the authorization.'),
    ('Chat', '401 No API key / Unauthorized', BOTH,
     'The secret the connection needs is missing or wrong (for example after an app change that cleared the secure properties).',
     'Set the secret again (Deploy form or exchange.json secret variable) and redeploy.'),
    ('Chat', 'MCP error -32602: Tool X not found', BOTH,
     'The tool name declared in the network is not one the MCP server offers.', 'Pick the tool again from the live list in the inspector.'),
    ('Chat', 'MCP 405 Method Not Allowed', BOTH,
     'The broker always calls `<connection url>/mcp`; the URL points at the host instead of the server.',
     'Use the full server URL as the connection URL, with transport path `/mcp`.'),
    ('Chat', 'Request and Response of a call are empty in the Tracer', ('v2',),
     'The broker runs at the default log level (INFO), which does not log payloads. Calls that only discover tools or agents never have a request or response.',
     'Deploy with `brokers:logging.level:DEBUG` in Deploy form → Deployment properties (test environments only), then chat again. Or, at INFO, add a Message Logging policy (`#[payload]`) to the MCP or agent connection: the chat then shows the bodies its gateway logged.'),
    ('Chat', 'Request and Response of an LLM call are empty in the Tracer', ('v1',),
     'A probabilistic broker never logs its LLM requests and responses, at any log level. Tool input and output and the messages sent to agents are logged at INFO already; calls that only discover tools or agents never have a request or response.',
     'Nothing to change in the log level: DEBUG adds nothing for a v1 broker. For the bodies an MCP server or agent receives, add a Message Logging policy (`#[payload]`) to that connection and read its gateway log.'),
    ('Chat', 'The chat stays on Working and no answer comes', BOTH,
     'The broker stopped without a final state, often because its LLM call failed, for example a model OpenAI has retired (`model_not_found`).',
     'Open the Agent Network Tracer for the task and look at the LLM call and the runtime log; pick a current model (for example `gpt-5.6-terra` with reasoning effort `LOW`) and deploy again.'),
    # ---- Editor
    ('Editor', 'The ACB canvas opens instead of Octoloom (v1)', ('v1',),
     'Anypoint Code Builder opens its own canvas for v1 network files.',
     'Octoloom closes those tabs again; to use the ACB canvas, use *Reopen Editor With…* or set `agentNetwork.keepOctoloomCanvas` to `false`.'),
]

TITLES = {'v1': 'Probabilistic', 'v2': 'Deterministic'}


def _slug(s):
    import re
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def tips_md(v, img, up='../../'):
    out = ['<span class="ol-pill">Agent Networks · ' + TITLES[v] + '</span>', '', f'# Tips: {TITLES[v].lower()} networks', '',
           '<p class="lede">Good practices with Octoloom that save builds, deploys and debugging, learned while building and testing '
           'the templates and tutorials.</p>', '']
    groups = []
    for g, *_ in TIPS:
        if g not in groups: groups.append(g)
    for g in groups:
        items = [t for t in TIPS if t[0] == g and v in t[2]]
        if not items: continue
        out += [f'## {g}', '']
        for _, title, kinds, text, shot in items:
            out += [f'### {title}', '', text.replace('{up}', up), '']
            if shot: out += [img(shot, up), '']
    out += ['---', '', f'**Something went wrong?** See [Troubleshooting](troubleshooting.md).', '']
    return '\n'.join(out)


def trouble_md(v, up='../../'):
    out = ['<span class="ol-pill">Agent Networks · ' + TITLES[v] + '</span>', '', f'# Troubleshooting: {TITLES[v].lower()} networks', '',
           '<p class="lede">The errors we met while building, publishing, deploying, running and chatting with '
           f'{TITLES[v].lower()} networks: what each one means and how to solve it. Look at the Problems bar and the '
           '"Agent Network CLI" output first: most errors are reported there with a fix before the CLI runs.</p>', '']
    groups = []
    for g, *_ in TROUBLE:
        if g not in groups: groups.append(g)
    for g in groups:
        items = [t for t in TROUBLE if t[0] == g and v in t[2]]
        if not items: continue
        out += [f'## {g}', '', '| You see | What it means | How to solve it |', '|---|---|---|']
        for _, msg, _k, meaning, fix in items:
            cell = lambda s: s.replace('{up}', up).replace('|', '\\|')
            out.append(f'| **{cell(msg)}** | {cell(meaning)} | {cell(fix)} |')
        out.append('')
    out += ['---', '', '**Still stuck?** Read the [Tips](tips.md), open the Agent Network Tracer on the failed chat, or report it with the '
            'feedback link in Octoloom.', '']
    return '\n'.join(out)
