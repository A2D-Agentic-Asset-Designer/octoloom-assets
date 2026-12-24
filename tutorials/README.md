# Octoloom tutorials

One tutorial for every template project in Octoloom for Agent Fabric. Each one gives you three paths:

1. **Just use it**: import the template from **New Project**, deploy it and chat with it.
2. **Learn step by step**: the same project, explained part by part (canvas, AgentScript flow, policies, deploy, chat, Tracer), with screenshots.
3. **Build it from scratch**: start from a blank project and build the same network with forms, menus and buttons only (no code), one screenshot per step.

New to Octoloom? Start with **[Getting started](getting-started.md)**, then pick a template. A good learning order is the smallest ones first: *Retail Returns* (deterministic) and *Customer Service* (probabilistic), then their governed and secured variants. No OpenAI key yet? The **Fully mocked** ones (*Hotel Concierge*, *Event Ticketing* and four more) use an A²D LLM mock, so you can deploy and chat with only an Anypoint org. No Anypoint org or gateway yet? Do **[Before you start](https://octoloom.a2d-ai.com/start/)** first.

## Probabilistic networks (Agent Network 1.0)

An LLM broker reads its instructions and picks agents and MCP tools.

| Tutorial | Kind | Agents | MCP | Policies |
|---|---|---|---|---|
| [Customer Service Broker](v1-customer-service/README.md) | Use case | 4 | 1 | 0 |
| [Employee Onboarding](v1-employee-onboarding/README.md) | Use case | 3 | 2 | 0 |
| [HR Leave Requests](v1-hr-leave/README.md) | Use case | 2 | 2 | 0 |
| [IT Helpdesk](v1-it-helpdesk/README.md) | Use case | 3 | 3 | 0 |
| [Patient Intake (demo data)](v1-patient-intake/README.md) | Use case | 3 | 1 | 0 |
| [Procurement Assistant](v1-procurement/README.md) | Use case | 2 | 5 | 0 |
| [Travel & Expense](v1-travel-expense/README.md) | Use case | 5 | 4 | 0 |
| [Fleet Maintenance (fully mocked)](v1-fleet-maintenance/README.md) | Fully mocked | 2 | 4 | 0 |
| [Hotel Concierge (fully mocked)](v1-hotel-concierge/README.md) | Fully mocked | 2 | 1 | 0 |
| [Library Services (fully mocked)](v1-library-services/README.md) | Fully mocked | 2 | 3 | 0 |
| [Parcel Delivery (fully mocked)](v1-parcel-delivery/README.md) | Fully mocked | 2 | 3 | 0 |
| [Customer Service Broker: governed](v1-customer-service-governed/README.md) | Governed | 4 | 1 | 5 |
| [Employee Onboarding: governed](v1-employee-onboarding-governed/README.md) | Governed | 3 | 2 | 6 |
| [HR Leave Requests: governed](v1-hr-leave-governed/README.md) | Governed | 2 | 2 | 6 |
| [IT Helpdesk: governed](v1-it-helpdesk-governed/README.md) | Governed | 3 | 3 | 6 |
| [Patient Intake (demo data): governed](v1-patient-intake-governed/README.md) | Governed | 3 | 1 | 5 |
| [Procurement Assistant: governed](v1-procurement-governed/README.md) | Governed | 2 | 5 | 6 |
| [Travel & Expense: governed](v1-travel-expense-governed/README.md) | Governed | 5 | 4 | 6 |
| [HR Leave Requests: secured](v1-hr-leave-secured/README.md) | Secured | 2 | 2 | 1 |
| [Patient Intake (demo data): secured](v1-patient-intake-secured/README.md) | Secured | 3 | 1 | 1 |
| [IDMC Customer Data Steward (needs Informatica IDMC)](v1-idmc-customer-steward/README.md) | IDMC | 0 | 4 | 0 |
| [Parcel Delivery (fully mocked): governed](v1-parcel-delivery-governed/README.md) | Fully mocked | 2 | 3 | 6 |

## Deterministic networks (Agent Network 2.0, AgentScript)

AgentScript flows decide every step: routers, gates, executors.

| Tutorial | Kind | Agents | MCP | Policies |
|---|---|---|---|---|
| [Field Service Dispatch](v2-field-service/README.md) | Use case | 3 | 4 | 0 |
| [IT Incident Response](v2-incident-response/README.md) | Use case | 5 | 2 | 0 |
| [Insurance Claims (FNOL to Payout)](v2-insurance-claims/README.md) | Use case | 4 | 2 | 0 |
| [KYC / AML Onboarding](v2-kyc-onboarding/README.md) | Use case | 2 | 3 | 0 |
| [Loan Origination](v2-loan-origination/README.md) | Use case | 5 | 3 | 0 |
| [Marketing Campaign Studio](v2-campaign-studio/README.md) | Use case | 2 | 4 | 0 |
| [Retail Returns](v2-retail-returns/README.md) | Use case | 2 | 1 | 0 |
| [Supply Chain Disruption](v2-supply-chain/README.md) | Use case | 4 | 3 | 0 |
| [Card Dispute (fully mocked)](v2-card-dispute/README.md) | Fully mocked | 2 | 2 | 0 |
| [Event Ticketing (fully mocked)](v2-event-ticketing/README.md) | Fully mocked | 2 | 2 | 0 |
| [Flight Rebooking (fully mocked)](v2-flight-rebooking/README.md) | Fully mocked | 3 | 2 | 0 |
| [Utility Outage (fully mocked)](v2-utility-outage/README.md) | Fully mocked | 3 | 2 | 0 |
| [Warranty Repair (fully mocked)](v2-warranty-repair/README.md) | Fully mocked | 3 | 1 | 0 |
| [Field Service Dispatch: governed](v2-field-service-governed/README.md) | Governed | 3 | 4 | 5 |
| [IT Incident Response: governed](v2-incident-response-governed/README.md) | Governed | 5 | 2 | 5 |
| [Insurance Claims (FNOL to Payout): governed](v2-insurance-claims-governed/README.md) | Governed | 4 | 2 | 5 |
| [KYC / AML Onboarding: governed](v2-kyc-onboarding-governed/README.md) | Governed | 2 | 3 | 5 |
| [Loan Origination: governed](v2-loan-origination-governed/README.md) | Governed | 5 | 3 | 6 |
| [Marketing Campaign Studio: governed](v2-campaign-studio-governed/README.md) | Governed | 2 | 4 | 5 |
| [Retail Returns: governed](v2-retail-returns-governed/README.md) | Governed | 2 | 1 | 5 |
| [Supply Chain Disruption: governed](v2-supply-chain-governed/README.md) | Governed | 4 | 3 | 5 |
| [IT Incident Response: secured](v2-incident-response-secured/README.md) | Secured | 5 | 2 | 2 |
| [KYC / AML Onboarding: secured](v2-kyc-onboarding-secured/README.md) | Secured | 2 | 3 | 2 |
| [Supply Chain Disruption: secured](v2-supply-chain-secured/README.md) | Secured | 4 | 3 | 2 |
| [IDMC Data Trust (needs Informatica IDMC)](v2-idmc-data-trust/README.md) | IDMC | 0 | 4 | 0 |
| [Flight Rebooking (fully mocked): governed](v2-flight-rebooking-governed/README.md) | Fully mocked | 3 | 2 | 6 |
| [Card Dispute (fully mocked): secured](v2-card-dispute-secured/README.md) | Fully mocked | 2 | 2 | 2 |

<!-- routers -->
## Model Routers (Agent Network 2.0)

One LLM endpoint on your gateway: the router picks the real model, checks the prompt and sends it to the right provider. No broker needed.

| Tutorial | Level | Models | Providers | Rules | Classifiers | Guardrails |
|---|---|---|---|---|---|---|
| [HR Helpdesk Router](router-hr-helpdesk/README.md) | Beginner | 3 | OpenAI | 2 | 0 | 1 |
| [Support Desk Router](router-support-desk/README.md) | Beginner | 3 | OpenAI | 3 | 0 | 1 |
| [Multi-Provider Router](router-multi-provider/README.md) | Beginner | 6 | OpenAI, Anthropic, Google Gemini | 3 | 0 | 1 |
| [Shopping Assistant Gateway](router-shopping-assistant/README.md) | Beginner | 3 | OpenAI, Anthropic | 1 | 0 | 1 |
| [Developer Copilot Router](router-dev-copilot/README.md) | Advanced | 3 | OpenAI | 2 | 0 | 0 |
| [Any-Client AI Gateway](router-any-client/README.md) | Advanced | 6 | OpenAI, Anthropic, Google Gemini | 2 | 0 | 0 |
| [Clinic Notes Router](router-clinic-notes/README.md) | Advanced | 2 | OpenAI | 1 | 1 | 1 |
| [Enterprise AI Gateway](router-enterprise-gateway/README.md) | Advanced | 7 | OpenAI, Anthropic, Google Gemini | 7 | 3 | 3 |
| [Public Records Router](router-public-records/README.md) | Advanced | 3 | OpenAI | 2 | 2 | 1 |
| [Travel Concierge Router](router-travel-concierge/README.md) | Advanced | 3 | OpenAI, Anthropic | 4 | 1 | 0 |
| [Claims Triage Router](router-claims-triage/README.md) | Expert | 2 | OpenAI | 2 | 1 | 1 |
| [Finance Analyst Router](router-finance-analyst/README.md) | Expert | 3 | OpenAI, Anthropic | 2 | 1 | 1 |
<!-- /routers -->

---
The tutorials are generated from the bundled templates with `tutorials/tools/build.py` and updated when the templates change. Screenshots use fake data.
