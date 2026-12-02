# Patient Intake (demo data)

> A clinic front desk: triage questions, insurance check and appointment booking from one conversation. Fictional patients only.

| | |
|---|---|
| Style | Probabilistic (Agent Network 1.0) |
| Kind | Use case |
| Agents / MCP servers | 3 / 1 |
| A2A protocol | 0.3.0 |
| Policies | none |
| Asset prefix | `octo_pi1` |
| Tutorial | [Patient Intake (demo data): tutorial](../tutorials/v1-patient-intake.md) |
| Files | [templates/v1-patient-intake](https://github.com/A2D-Agentic-Asset-Designer/octoloom-assets/tree/main/templates/v1-patient-intake) |

## Watch it built

<video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v1-patient-intake.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos/tut/tut-v1-patient-intake.mp4" aria-label="Patient Intake (demo data): build it from scratch" style="width:100%;border-radius:8px"></video>

The walkthrough of the [tutorial](../tutorials/v1-patient-intake.md), Path 3: Build it from scratch.

![The network canvas](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-patient-intake/img/canvas.png)
<small>The network canvas</small>

![Chat with the deployed broker](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v1-patient-intake/img/chat.png)
<small>Chat with the deployed broker</small>


A clinic front desk: triage questions, insurance check and appointment booking from one conversation. Fictional patients only.

- Style: Probabilistic (Agent Network 1.0): the LLM broker picks agents and tools from its instructions.
- Agents: Triage Nurse Agent (A2A 0.3.0, Vertex), Scheduling Agent (A2A 0.3.0, MuleSoft), Insurance Verification Agent (A2A 0.3.0, Bedrock)
- MCP servers: Clinic Records MCP (lookup_patient, record_intake)

All agents and MCP servers are public A2D mocks, so the network runs without any other system. No credentials are stored in this template.

## Deploy in 3 steps

1. **Setup & Connect**: connect Agent Fabric (connected app client ID and secret, organization). A²D is not needed: the mock URLs are already the defaults in `exchange.json`.
2. In `exchange.json`, fill in `ingressgw.url` (ingress gateway base url). In **Projects & Deploy**, click **Deploy** on this project (or **Build & Deploy** in the editor) and pick your gateway. Octoloom asks for each secret variable; nothing you type is stored:
   - `openai.apiKey`: your OpenAI API key (required)
3. When the status light turns green (**Deployed and running**), click **Open chat** and paste a prompt below. The **Tracer** icon under a reply opens the task in the Agent Network Tracer, with each agent and tool call.

## Try it

- **P-5001 has had a sore throat and fever for 3 days**
  - You should see: Clinic Records `lookup_patient`: Alex Demo, HealthPlus, penicillin allergy. Triage Nurse: urgency "soon". Scheduling books APT-9101 tomorrow 09:40 with Dr. Brandt, Insurance Verification: 20 CHF co-pay, `record_intake` saves IN-3301.
- **Book a check-up for P-5002, insurance HealthPlus**
  - You should see: Triage "routine", Scheduling books APT-9102 on 2026-11-27 14:00 with Dr. Okafor. The record says Sam Example is insured with CareOne (no co-pay), so the broker may point out the mismatch.
- **P-5001 has chest pain right now**
  - You should see: Triage Nurse: "emergency". The broker stops and tells the patient to call emergency services; no appointment is booked.

The broker is probabilistic: the LLM picks the agents and tools, so the wording and the order of the calls can change between runs. The ids and numbers come from the mocks and stay the same.
