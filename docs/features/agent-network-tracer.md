<span class="ol-pill">Chat and observe</span>

# Agent Network Tracer

<p class="lede"><strong>The tasks of a broker from the Agent Fabric logs: the path each task took through the flow, its story, messages and raw logs.</strong> Understand what a broker did for a real request, after the fact.</p>

!!! info "Where to find it"
    Chat → **Show the tracer** · the Tracer icon under a reply

!!! example "Watch: Chat, traces and the Agent Network Tracer"
    Talk to a broker, read every span, follow a task through the network.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos/feat/chat-traces-tracer.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos/feat/chat-traces-tracer.mp4" aria-label="Chat, traces and the Agent Network Tracer" style="width:100%;border-radius:8px"></video>

!!! example "Watch: Data flow in the Tracer and the chat"
    The values one task carried on the Tracer graph, and which agent, tool or model got which value.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-tracer-data-flow.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-tracer-data-flow.mp4" aria-label="Data flow in the Tracer and the chat" style="width:100%;border-radius:8px"></video>

<figure markdown>
![The Agent Network Tracer: tasks, the path on the broker graph, the story](../assets/ui/tracer-annot-light.webp#only-light){ loading=lazy }
![The Agent Network Tracer: tasks, the path on the broker graph, the story](../assets/ui/tracer-annot-dark.webp#only-dark){ loading=lazy }
<figcaption>The Agent Network Tracer: tasks, the path on the broker graph, the story</figcaption>
</figure>

| # | Control | What it does |
|---|---|---|
| <span class="ol-n">1</span> | **Collapse the left side** | Collapse the left side (the chat keeps the space) |
| <span class="ol-n">2</span> | **Network** | The agent network (read-only) |
| <span class="ol-n">3</span> | **The trace of a reply** | The trace of a reply: pick the trace icon under a deployed reply |
| <span class="ol-n">4</span> | **Deployed and running · Sandbox / example** | Deployed and running · Sandbox / example-gateway |
| <span class="ol-n">5</span> | **Check status** | Ask Agent Fabric for the deployment status |
| <span class="ol-n">6</span> | **Load the trace again** | Reload the trace |
| <span class="ol-n">7</span> | **Full height** | Full height: the trace takes the whole panel |
| <span class="ol-n">8</span> | **Back to the network** | Return to the network canvas |
| <span class="ol-n">9</span> | **Broker** | Broker: The broker that handles the message, and its gateway request. Click to choose its colour. |
| <span class="ol-n">10</span> | **Agent** | Agent: A2A calls to agents. Click to choose its colour. |
| <span class="ol-n">11</span> | **LLM** | LLM: Calls to a language model (OpenAI, Gemini, Bedrock, Azure…). Click to choose its colour. |
| <span class="ol-n">12</span> | **MCP** | MCP: MCP tool calls (tools/call). Click to choose its colour. |
| <span class="ol-n">13</span> | **Error** | Error: A span that failed, whatever it calls. Click to choose its colour. |
| <span class="ol-n">14</span> | **Running** | Show only the running deployments |
| <span class="ol-n">15</span> | **Deployed** | The broker deployed to your gateway |
| <span class="ol-n">16</span> | **Local** | The broker running on this machine (Run locally, Docker) |
| <span class="ol-n">17</span> | **Use another URL** | Chat with a broker at a different URL |
| <span class="ol-n">18</span> | **Copy URL** | Copy the broker URL |
| <span class="ol-n">19</span> | **Authentication** | Authentication: none |
| <span class="ol-n">20</span> | **Show raw JSON for every reply** | Show the raw A2A JSON under each reply |
| <span class="ol-n">21</span> | **New conversation** | New conversation (new context) |
| <span class="ol-n">22</span> | **Share this broker** | Share this broker: A²D sessions (invite people by email, see their feedback here) or a web chat app (opens a dialog) |
| <span class="ol-n">23</span> | **Full height** | Full height: the chat takes the whole panel |
| <span class="ol-n">24</span> | **Collapse the chat** | Collapse the chat (the left side keeps the space) |
| <span class="ol-n">25</span> | **Live progress is on** | Live progress is on: you see each step of the broker as it happens. Click to turn it off. |
| <span class="ol-n">26</span> | **Send** | Send (Enter) |
| <span class="ol-n">27</span> | **Hide the tracer** | Hide the tracer panel |
| <span class="ol-n">28</span> | **App 1/1** | Tracing with the Agent Fabric connected app · 1 of 1 APIs reachable. Click for details. |

## How to use it

1. Open the tracer at the bottom of the chat.

2. Pick a task on the left.

3. Read the path on the **Graph** (or **Tree**, **List**); the detail column shows **Story**, **Message**, **Log** and **Raw**.

    <figure markdown>
    ![The tracer with every node minimized](../assets/ui/tracer-mini-light.webp#only-light){ loading=lazy }
    ![The tracer with every node minimized](../assets/ui/tracer-mini-dark.webp#only-dark){ loading=lazy }
    <figcaption>The tracer with every node minimized</figcaption>
    </figure>

## In detail

Click the **Agent Network Tracer** button on a project's **Deployed and running** box (or its **Running locally** box, for the local run) in Projects & Deploy, or the **Agent Network Tracer** icon under a deployed chat reply or a reply of a running local run. The chat panel opens with the Tracer below the network and the chat. The **Full height** icon at the right end of the Tracer header hides the network and the chat; press it again to bring them back.

- **Tasks** (left): the broker's tasks in the period you pick, newest first, with their nodes, time and tools. Error-only runs are marked in red. Opening a task also shows its span waterfall in the chat's **Trace** view above (top left).
- **Task** (middle): **Graph** draws the broker's `.agent` flow with Octoloom's own cards and the path the task took: numbered hops, and dimmed nodes it didn't reach. **Minimize all** (the workflow icon at the top left of the graph, one node branching to two) turns the cards into icons, as on the flow canvas, so long flows fit; press it again (**Open all**, two linked cards) to bring them back. **Tree** lists the nodes in order (iterations for v1 brokers) and **List** shows every log line.

  - **Data flow on the graph** (the data icon, AgentScript brokers, on by default): the dotted data lines of the flow canvas on the task's graph. When the broker stored the task (Object Store), each chip carries that task's value (*order_id = "A-1001"*), secrets scrubbed; hover a line for every field and its value. Lines of steps the task did not reach are faded. Click a chip to open the step that used the value. Without a stored story the lines show without values.

- **Detail** (right): **Status** (data sources), **Story** (the conversation, node outputs and failed tools the broker stored), **Message**, **Metadata**, **Log**, **Raw** and **JSON**. The task's Observability spans are in the chat's **Trace** view above, which opens when you open the task.
- **JSON** is the whole task as one document (`octoloom.tracer.task/v1`) or NDJSON, to send to Splunk or Datadog. Credentials are masked.
- Drag the edges of the Tasks and Detail columns to resize them; the arrow buttons hide or show them.
- **Read-only**: the Tracer only reads from Log Search, runtime logs, Object Store and Observability, and never changes anything in your organization. The organization, environment and broker come from the project's deployment. The Agent Fabric connected app makes the calls from VS Code; tokens never reach the webview.
- The **access pill** (for example *App 10/10*) checks each Anypoint API the Tracer uses. When one fails, it names the permission to add to the connected app, or offers to trace with your own Anypoint Code Builder sign-in instead. The choice is remembered per connection.
- **Local runs** (v2): switch the chat to **Local** while **Run locally** is running and the Tracer reads the Docker logs of the local agent graph (`docker compose logs`, read-only; the header says *Local · Docker / localhost:<port> / <broker>*). Tasks, the Graph path, Tree, List, Message, Metadata, Log and JSON work as for a deployment, and nothing is called in your organization. **Story** and the spans are not available locally: the local agent graph keeps its state in memory and the CLI plugin runs it with tracing off, so **Status** shows *Not available for local runs*. The logs live as long as the containers: a stopped local run has no Tracer. The fully mocked templates (*Event Ticketing*, *Warranty Repair*, *Utility Outage*) run locally without an LLM key.

  

## Buttons and components

The same text as the in-app **Explain** button (click the floating **i**, then the item).

### Agent Network Tracer

Shows what a deployed broker did for each task: the nodes it ran, the tools and LLMs it called, what failed and why. Read-only: it only reads logs and task state from Anypoint (Log Search, runtime logs, Object Store and Observability spans) and never changes anything in your organization. The organization, environment and broker come from the project's deployment, and the Agent Fabric connected app makes the calls. Three columns: Tasks, the task (Graph, Tree or List) and the detail of what you pick.

**When to use it:** After a chat turn or a failed task on a deployed broker, or on a broker of a running local run, to see the path it took and where it went wrong. It needs a deployed, running broker or a running local run (Run locally).

<figure markdown>
![The Agent Network Tracer: tasks, the path on the broker graph, the story](../assets/ui/tracer-light.webp#only-light){ loading=lazy }
![The Agent Network Tracer: tasks, the path on the broker graph, the story](../assets/ui/tracer-dark.webp#only-dark){ loading=lazy }
<figcaption>The Agent Network Tracer: tasks, the path on the broker graph, the story</figcaption>
</figure>

**Examples and details:**

- Agent Network Tracer button on a "Deployed and running" box in Projects & Deploy: opens the chat with the Tracer below it. The "Running locally" box has the same button: it opens the chat on Local with the Tracer of the local run
- Agent Network Tracer icon under a deployed chat reply: opens that turn's task (logs arrive about 20 seconds after a turn). A reply of a running local run has the same icon: the task comes from the local Docker logs
- Graph: the broker's .agent flow with the path taken (numbered hops); nodes not reached are dimmed. Tree: the nodes in order; List: every log line
- Click a node or a line, then read it in Message, Metadata or Log (the spans are in the chat's Trace view); Story shows the conversation and node outputs the broker stored
- JSON: the whole task as one document (or NDJSON) for Splunk or Datadog, with credentials masked
- The access pill (App 10/10) checks each Anypoint API; when one fails it names the permission to add to the connected app, or traces with your own Anypoint Code Builder sign-in instead
- Drag the edges of the Tasks and detail columns to resize them; the arrow buttons hide or show them. Full height hides the network and the chat; the full-height icon in the chat header does the opposite (chat only)
- The request and response of each call (tool input and output, LLM prompts and answers, messages to and from agents) are only logged at DEBUG: deploy the broker with brokers:logging.level:DEBUG in Deploy form › Deployment properties, in test environments only. This is for v2 brokers: a v1 broker logs tool input and output and the messages to and from agents at INFO already, DEBUG adds nothing, and it never logs its LLM prompts. At INFO the Tracer still shows the path, the nodes and errors
- v1 brokers: Mule logs carry no trace id, so the spans are found by time (the [BROKER] span that covers the task) and marked "matched by time"; v2 brokers match by trace id
- Opening a task in the Tasks list also shows its span waterfall in the chat's Trace view (top left); the Full height icon at the right of the Tracer header gives the Tracer the whole panel
- Minimize all (the workflow icon top left of the Graph: one node branching to two) turns every node into its icon so long flows fit; the path taken stays highlighted. Press it again (Open all, two linked cards) to bring the cards back. The choice is kept per broker file
- Local runs (v2): switch the chat to Local while Run locally is running and the Tracer reads the Docker logs of the local agent graph (header "Local · Docker / localhost:<port> / <broker>"). Tasks, the Graph path, Tree, List, Message, Metadata, Log and JSON work as for a deployment; Story and the spans are not available locally (the local agent graph keeps its state in memory and runs with tracing off), and Status says so. Nothing is called in your organization
- Large environments: the broker is found among all API Manager instances (every page is read), so it works with hundreds of APIs. Runtime logs and the Object Store are found through the deployment named in the broker's upstream URL (http://<deployment>:8081/<broker>/)
- Story on every control plane: the Object Store is read from the control plane of the Agent Fabric connection (US anypoint.mulesoft.com, EU eu1.anypoint.mulesoft.com, Gov), so an EU organization finds its stores in eu-central-1 / eu-west-1

### Tracer Data flow

The Data flow icon in the Graph view of the Agent Network Tracer (AgentScript brokers, on by default) draws the dotted data lines of the canvas Data flow on the task's graph: from the step that produces a value (the request, an output field, a variable) to every step that uses it. When the broker stored the task (Object Store), each chip carries the value of that task, secrets scrubbed; hover a line for every field and its value. Lines of steps the task did not reach are faded, so the data of the path taken stands out. Click a chip to open the step that used the value. Nothing is changed in the .agent file or in your organization: the values come from the same lookup as the Story tab.

**When to use it:** Following which value went where in one task, or why a step got an empty value.

<figure markdown>
![The tracer with every node minimized](../assets/ui/tracer-mini-light.webp#only-light){ loading=lazy }
![The tracer with every node minimized](../assets/ui/tracer-mini-dark.webp#only-dark){ loading=lazy }
<figcaption>The tracer with every node minimized</figcaption>
</figure>

**Examples and details:**

- Open a task, Graph: Extract Booking → Availability Gate shows event_id = "EV-501"
- Hover a line: every field it carries with its value in this task
- The data icon hides the lines; the path taken stays
- No stored story (no Object Store): the lines show without values
