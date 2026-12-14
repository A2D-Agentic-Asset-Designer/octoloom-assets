<span class="ol-pill">Agent Networks · Deterministic</span>

# Deterministic templates

<p class="lede">The 27 ready-to-run deterministic templates (Deterministic (Agent Network 2.0, AgentScript)). Open one with **New Project**; every upstream is a public A²D mock. You need an Anypoint organization with Agent Fabric, a gateway and a connected app: see [Before you start](../../start/index.md).</p>

<div class="grid cards" markdown>

-   **[Insurance Claims (FNOL to Payout)](../../catalog/v2-insurance-claims.md)**

    ![Insurance Claims (FNOL to Payout)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-insurance-claims/img/canvas.png){ loading=lazy }

    <small>Use case · 4 agents · 2 MCP · 0 policies</small>

    Classify a claim, check coverage, gate on fraud risk, then settle through adjuster and payment agents.

-   **[Insurance Claims (FNOL to Payout): governed](../../catalog/v2-insurance-claims-governed.md)**

    ![Insurance Claims (FNOL to Payout): governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-insurance-claims-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 4 agents · 2 MCP · 5 policies</small>

    Classify a claim, check coverage, gate on fraud risk, then settle through adjuster and payment agents. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Retail Returns](../../catalog/v2-retail-returns.md)**

    ![Retail Returns](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-retail-returns/img/canvas.png){ loading=lazy }

    <small>Use case · 2 agents · 1 MCP · 0 policies</small>

    The smallest deterministic flow: extract the order, check eligibility, create the RMA and refund.

-   **[Retail Returns: governed](../../catalog/v2-retail-returns-governed.md)**

    ![Retail Returns: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-retail-returns-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 2 agents · 1 MCP · 5 policies</small>

    The smallest deterministic flow: extract the order, check eligibility, create the RMA and refund. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Loan Origination](../../catalog/v2-loan-origination.md)**

    ![Loan Origination](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-loan-origination/img/canvas.png){ loading=lazy }

    <small>Use case · 5 agents · 3 MCP · 0 policies</small>

    Five agents (A2A 1.0 and 0.3.0) and three banking tool servers take a loan from application to decision.

-   **[Loan Origination: governed](../../catalog/v2-loan-origination-governed.md)**

    ![Loan Origination: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-loan-origination-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 5 agents · 3 MCP · 6 policies</small>

    Five agents (A2A 1.0 and 0.3.0) and three banking tool servers take a loan from application to decision. Adds built-in policies: a2a-v1-pii-detector, header-injection, a-two-a-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Field Service Dispatch](../../catalog/v2-field-service.md)**

    ![Field Service Dispatch](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-field-service/img/canvas.png){ loading=lazy }

    <small>Use case · 3 agents · 4 MCP · 0 policies</small>

    Diagnose an equipment fault, check parts and weather, and dispatch or resolve remotely.

-   **[Field Service Dispatch: governed](../../catalog/v2-field-service-governed.md)**

    ![Field Service Dispatch: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-field-service-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 3 agents · 4 MCP · 5 policies</small>

    Diagnose an equipment fault, check parts and weather, and dispatch or resolve remotely. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Marketing Campaign Studio](../../catalog/v2-campaign-studio.md)**

    ![Marketing Campaign Studio](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-campaign-studio/img/canvas.png){ loading=lazy }

    <small>Use case · 2 agents · 4 MCP · 0 policies</small>

    A tool-heavy deterministic flow: two agents and four marketing tool servers build and launch a campaign.

-   **[Marketing Campaign Studio: governed](../../catalog/v2-campaign-studio-governed.md)**

    ![Marketing Campaign Studio: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-campaign-studio-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 2 agents · 4 MCP · 5 policies</small>

    A tool-heavy deterministic flow: two agents and four marketing tool servers build and launch a campaign. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Supply Chain Disruption](../../catalog/v2-supply-chain.md)**

    ![Supply Chain Disruption](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-supply-chain/img/canvas.png){ loading=lazy }

    <small>Use case · 4 agents · 3 MCP · 0 policies</small>

    A late or short shipment is assessed against stock; severe delays are rerouted and customers told, other cases get a mitigation plan.

-   **[Supply Chain Disruption: governed](../../catalog/v2-supply-chain-governed.md)**

    ![Supply Chain Disruption: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-supply-chain-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 4 agents · 3 MCP · 5 policies</small>

    A late or short shipment is assessed against stock; severe delays are rerouted and customers told, other cases get a mitigation plan. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Supply Chain Disruption: secured](../../catalog/v2-supply-chain-secured.md)**

    ![Supply Chain Disruption: secured](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-supply-chain-secured/img/canvas.png){ loading=lazy }

    <small>Secured · 4 agents · 3 MCP · 2 policies</small>

    A late or short shipment is assessed against stock; severe delays are rerouted and customers told, other cases get a mitigation plan. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM behind a gateway URL, outbound message logging.

-   **[KYC / AML Onboarding](../../catalog/v2-kyc-onboarding.md)**

    ![KYC / AML Onboarding](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding/img/canvas.png){ loading=lazy }

    <small>Use case · 2 agents · 3 MCP · 0 policies</small>

    New banking customers are screened (document, sanctions, risk score); low risk opens the account, medium goes to an analyst, high opens a compliance case.

-   **[KYC / AML Onboarding: governed](../../catalog/v2-kyc-onboarding-governed.md)**

    ![KYC / AML Onboarding: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 2 agents · 3 MCP · 5 policies</small>

    New banking customers are screened (document, sanctions, risk score); low risk opens the account, medium goes to an analyst, high opens a compliance case. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[KYC / AML Onboarding: secured](../../catalog/v2-kyc-onboarding-secured.md)**

    ![KYC / AML Onboarding: secured](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-kyc-onboarding-secured/img/canvas.png){ loading=lazy }

    <small>Secured · 2 agents · 3 MCP · 2 policies</small>

    New banking customers are screened (document, sanctions, risk score); low risk opens the account, medium goes to an analyst, high opens a compliance case. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM behind a gateway URL, outbound message logging.

-   **[IT Incident Response](../../catalog/v2-incident-response.md)**

    ![IT Incident Response](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-incident-response/img/canvas.png){ loading=lazy }

    <small>Use case · 5 agents · 2 MCP · 0 policies</small>

    Alerts are classified; P1s become a major incident with on-call page and status page, others go to the network, database or application specialist.

-   **[IT Incident Response: governed](../../catalog/v2-incident-response-governed.md)**

    ![IT Incident Response: governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-incident-response-governed/img/canvas.png){ loading=lazy }

    <small>Governed · 5 agents · 2 MCP · 5 policies</small>

    Alerts are classified; P1s become a major incident with on-call page and status page, others go to the network, database or application specialist. Adds built-in policies: a2a-v1-pii-detector, header-injection, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[IT Incident Response: secured](../../catalog/v2-incident-response-secured.md)**

    ![IT Incident Response: secured](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-incident-response-secured/img/canvas.png){ loading=lazy }

    <small>Secured · 5 agents · 2 MCP · 2 policies</small>

    Alerts are classified; P1s become a major incident with on-call page and status page, others go to the network, database or application specialist. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM behind a gateway URL, outbound message logging.

-   **[Event Ticketing (fully mocked)](../../catalog/v2-event-ticketing.md)**

    ![Event Ticketing (fully mocked)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-event-ticketing/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 2 agents · 2 MCP · 0 policies</small>

    Extract the event, check availability, reserve the seats and issue the tickets, or join the waitlist. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

-   **[Warranty Repair (fully mocked)](../../catalog/v2-warranty-repair.md)**

    ![Warranty Repair (fully mocked)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-warranty-repair/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 3 agents · 1 MCP · 0 policies</small>

    Check the device warranty: covered repairs are booked and confirmed, the others get a quote. Three agents, one tool server. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

-   **[Utility Outage (fully mocked)](../../catalog/v2-utility-outage.md)**

    ![Utility Outage (fully mocked)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-utility-outage/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 3 agents · 2 MCP · 0 policies</small>

    A known outage gets status updates and a bill credit; an unknown one gets a ticket and a field crew. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

-   **[Flight Rebooking (fully mocked)](../../catalog/v2-flight-rebooking.md)**

    ![Flight Rebooking (fully mocked)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 3 agents · 2 MCP · 0 policies</small>

    Check a disrupted booking: cancelled flights, and long delays for Gold members, are rebooked on a held seat; other delays get compensation. A router with two routes and a mixed and/or condition, an executor with bound arguments. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

-   **[Flight Rebooking (fully mocked): governed](../../catalog/v2-flight-rebooking-governed.md)**

    ![Flight Rebooking (fully mocked): governed](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-flight-rebooking-governed/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 3 agents · 2 MCP · 6 policies</small>

    Check a disrupted booking: cancelled flights, and long delays for Gold members, are rebooked on a held seat; other delays get compensation. A router with two routes and a mixed and/or condition, an executor with bound arguments. Three agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Adds built-in policies: a-two-a-pii-detector, header-injection, a2a-v1-pii-detector, mcp-pii-detector, mcp-schema-validation, rate-limiting.

-   **[Card Dispute (fully mocked)](../../catalog/v2-card-dispute.md)**

    ![Card Dispute (fully mocked)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 2 agents · 2 MCP · 0 policies</small>

    Dispute a card payment: unknown payments block the card and open a fraud case in one step (an MCP tool and an agent), small or premium wrong-amount payments get an instant credit without the LLM, the others go to the merchant. Two agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed.

-   **[Card Dispute (fully mocked): secured](../../catalog/v2-card-dispute-secured.md)**

    ![Card Dispute (fully mocked): secured](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-card-dispute-secured/img/canvas.png){ loading=lazy }

    <small>Fully mocked · 2 agents · 2 MCP · 2 policies</small>

    Dispute a card payment: unknown payments block the card and open a fraud case in one step (an MCP tool and an agent), small or premium wrong-amount payments get an instant credit without the LLM, the others go to the merchant. Two agents, two tool servers. Fully mocked: the LLM is an A²D LLM mock too, so no OpenAI key is needed. Secured: authenticated connections (Basic, Client ID enforcement) with secret variables, the LLM on the A²D LLM mock, outbound message logging.

-   **[IDMC Data Trust (needs Informatica IDMC)](../../catalog/v2-idmc-data-trust.md)**

    ![IDMC Data Trust (needs Informatica IDMC)](https://raw.githubusercontent.com/A2D-Agentic-Asset-Designer/octoloom-assets/main/tutorials/v2-idmc-data-trust/img/canvas.png){ loading=lazy }

    <small>Informatica IDMC · 0 agents · 4 MCP · 0 policies</small>

    A deterministic flow over four Informatica shared MCP servers: classify the request, then verify the address, search the catalog with data quality scores, or resolve the customer in MDM. Needs your own Informatica IDMC org and an IDMC MCP client (OAuth 2.0 client credentials).

</div>

| Template | Kind | Agents | MCP | Policies | Tutorial |
|---|---|---|---|---|---|
| [Insurance Claims (FNOL to Payout)](../../catalog/v2-insurance-claims.md) | Use case | 4 | 2 | 0 | [Tutorial](../../tutorials/v2-insurance-claims.md) |
| [Insurance Claims (FNOL to Payout): governed](../../catalog/v2-insurance-claims-governed.md) | Governed | 4 | 2 | 5 | [Tutorial](../../tutorials/v2-insurance-claims-governed.md) |
| [Retail Returns](../../catalog/v2-retail-returns.md) | Use case | 2 | 1 | 0 | [Tutorial](../../tutorials/v2-retail-returns.md) |
| [Retail Returns: governed](../../catalog/v2-retail-returns-governed.md) | Governed | 2 | 1 | 5 | [Tutorial](../../tutorials/v2-retail-returns-governed.md) |
| [Loan Origination](../../catalog/v2-loan-origination.md) | Use case | 5 | 3 | 0 | [Tutorial](../../tutorials/v2-loan-origination.md) |
| [Loan Origination: governed](../../catalog/v2-loan-origination-governed.md) | Governed | 5 | 3 | 6 | [Tutorial](../../tutorials/v2-loan-origination-governed.md) |
| [Field Service Dispatch](../../catalog/v2-field-service.md) | Use case | 3 | 4 | 0 | [Tutorial](../../tutorials/v2-field-service.md) |
| [Field Service Dispatch: governed](../../catalog/v2-field-service-governed.md) | Governed | 3 | 4 | 5 | [Tutorial](../../tutorials/v2-field-service-governed.md) |
| [Marketing Campaign Studio](../../catalog/v2-campaign-studio.md) | Use case | 2 | 4 | 0 | [Tutorial](../../tutorials/v2-campaign-studio.md) |
| [Marketing Campaign Studio: governed](../../catalog/v2-campaign-studio-governed.md) | Governed | 2 | 4 | 5 | [Tutorial](../../tutorials/v2-campaign-studio-governed.md) |
| [Supply Chain Disruption](../../catalog/v2-supply-chain.md) | Use case | 4 | 3 | 0 | [Tutorial](../../tutorials/v2-supply-chain.md) |
| [Supply Chain Disruption: governed](../../catalog/v2-supply-chain-governed.md) | Governed | 4 | 3 | 5 | [Tutorial](../../tutorials/v2-supply-chain-governed.md) |
| [Supply Chain Disruption: secured](../../catalog/v2-supply-chain-secured.md) | Secured | 4 | 3 | 2 | [Tutorial](../../tutorials/v2-supply-chain-secured.md) |
| [KYC / AML Onboarding](../../catalog/v2-kyc-onboarding.md) | Use case | 2 | 3 | 0 | [Tutorial](../../tutorials/v2-kyc-onboarding.md) |
| [KYC / AML Onboarding: governed](../../catalog/v2-kyc-onboarding-governed.md) | Governed | 2 | 3 | 5 | [Tutorial](../../tutorials/v2-kyc-onboarding-governed.md) |
| [KYC / AML Onboarding: secured](../../catalog/v2-kyc-onboarding-secured.md) | Secured | 2 | 3 | 2 | [Tutorial](../../tutorials/v2-kyc-onboarding-secured.md) |
| [IT Incident Response](../../catalog/v2-incident-response.md) | Use case | 5 | 2 | 0 | [Tutorial](../../tutorials/v2-incident-response.md) |
| [IT Incident Response: governed](../../catalog/v2-incident-response-governed.md) | Governed | 5 | 2 | 5 | [Tutorial](../../tutorials/v2-incident-response-governed.md) |
| [IT Incident Response: secured](../../catalog/v2-incident-response-secured.md) | Secured | 5 | 2 | 2 | [Tutorial](../../tutorials/v2-incident-response-secured.md) |
| [Event Ticketing (fully mocked)](../../catalog/v2-event-ticketing.md) | Fully mocked | 2 | 2 | 0 | [Tutorial](../../tutorials/v2-event-ticketing.md) |
| [Warranty Repair (fully mocked)](../../catalog/v2-warranty-repair.md) | Fully mocked | 3 | 1 | 0 | [Tutorial](../../tutorials/v2-warranty-repair.md) |
| [Utility Outage (fully mocked)](../../catalog/v2-utility-outage.md) | Fully mocked | 3 | 2 | 0 | [Tutorial](../../tutorials/v2-utility-outage.md) |
| [Flight Rebooking (fully mocked)](../../catalog/v2-flight-rebooking.md) | Fully mocked | 3 | 2 | 0 | [Tutorial](../../tutorials/v2-flight-rebooking.md) |
| [Flight Rebooking (fully mocked): governed](../../catalog/v2-flight-rebooking-governed.md) | Fully mocked | 3 | 2 | 6 | [Tutorial](../../tutorials/v2-flight-rebooking-governed.md) |
| [Card Dispute (fully mocked)](../../catalog/v2-card-dispute.md) | Fully mocked | 2 | 2 | 0 | [Tutorial](../../tutorials/v2-card-dispute.md) |
| [Card Dispute (fully mocked): secured](../../catalog/v2-card-dispute-secured.md) | Fully mocked | 2 | 2 | 2 | [Tutorial](../../tutorials/v2-card-dispute-secured.md) |
| [IDMC Data Trust (needs Informatica IDMC)](../../catalog/v2-idmc-data-trust.md) | Informatica IDMC | 0 | 4 | 0 | [Tutorial](../../tutorials/v2-idmc-data-trust.md) |

---

**Before you deploy:** read the [Tips](tips.md). **Something failed?** See [Troubleshooting](troubleshooting.md). All templates of both styles, with filters: [All templates](../../catalog/index.md).
