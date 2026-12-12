<span class="ol-pill">Connect and secure</span>

# LLM authentication

<p class="lede"><strong>How a broker authenticates to its LLM: an API key, OAuth 2.0 client credentials or, on v2 LLM connections, **OAuth 2.0 JWT bearer (signed JWT)**: the gateway signs a JWT with your private key and trades it at the token endpoint for an access token.</strong> Keys stay out of the files: they are secret variables asked at deploy time. JWT bearer lets an LLM gateway that only accepts signed assertions be used without a shared client secret.</p>

!!! info "Where to find it"
    LLM card → **Authentication** · v2 LLM connection → **Authentication**

!!! example "Watch: OAuth 2.0 JWT bearer for LLMs"
    A version 2 LLM connection that signs a JWT with your key and trades it for an access token: Signing key, Issuer, Mode and the optional claims.

    <video controls playsinline preload="none" poster="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-llm-jwt-bearer.png" src="https://a2d-agentic-asset-designer.github.io/octoloom-videos-2/feat/feat-llm-jwt-bearer.mp4" aria-label="OAuth 2.0 JWT bearer for LLMs" style="width:100%;border-radius:8px"></video>

<figure markdown>
![A v2 LLM connection with OAuth 2.0 JWT bearer](../assets/ui/network-v2-llm-jwt-bearer-light.webp#only-light){ loading=lazy }
![A v2 LLM connection with OAuth 2.0 JWT bearer](../assets/ui/network-v2-llm-jwt-bearer-dark.webp#only-dark){ loading=lazy }
<figcaption>A v2 LLM connection with OAuth 2.0 JWT bearer</figcaption>
</figure>

<figure markdown>
![The LLM in the broker inspector](../assets/ui/network-v1-exchange-llm-light.webp#only-light){ loading=lazy }
![The LLM in the broker inspector](../assets/ui/network-v1-exchange-llm-dark.webp#only-dark){ loading=lazy }
<figcaption>The LLM in the broker inspector</figcaption>
</figure>

## How to use it

1. Select the LLM card (or its connection on a v2 network) and choose the authentication kind.

2. For **OAuth 2.0 JWT bearer**, fill in **Signing key** (an RSA PKCS#8 PEM key of at least 2048 bits, as a secret variable such as `${openai.signingKey}`) and **Issuer**; optionally Mode, Token endpoint, Audience, Subject, Client ID, Key ID, Scope and the lifetimes.

3. The Problems bar checks the rules: JWT bearer is for v2 LLM connections only, Signing key and Issuer are required, and a literal key is a warning.

4. Enter the variable names; the values are asked at deploy time.

## In detail

By default an LLM connection uses an **API key** and the gateway adds its transcoding policy. For an LLM behind your own gateway that expects a **JWT**, choose *OAuth 2.0 client credentials* on the connection: the egress gateway fetches the token from your identity provider, caches it and sends `Authorization: Bearer <token>` with every LLM call.

- **Fill in for…** writes the authentication block and the `exchange.json` variables for Microsoft Entra ID, Okta, Auth0, Keycloak, Salesforce, Amazon Cognito, PingOne, Anypoint connected apps or any other provider. **Show steps** lists the setup at the provider.
- The LLM must declare an **Input format** (`openai`, `anthropic` or `gemini`) and the kind under *Supported authentication*, otherwise the CLI only accepts an API key (build error 3060). Octoloom flags this in Problems and adds both before a build when the platform is clear. API key setups are not changed.



## Buttons and components

The same text as the in-app **Explain** button (click the floating **i**, then the item).

### LLM provider

<div class="grid" markdown>

![card-llm](../assets/ui/card-llm-light.webp#only-light){ loading=lazy }
![card-llm](../assets/ui/card-llm-dark.webp#only-dark){ loading=lazy }

The model provider and models brokers may use. The key comes from a connection secret at deploy time. A dashed icon tile means the LLM is referenced from Exchange (an exchange.json dependency, classifier llm-metadata), not declared in this project; its Platform and Models are read-only on the card.

**When to use it:** Every network that has a 1.0 broker or AgentScript LLM nodes.

</div>

**Examples and details:**

- OpenAI gpt-5.6-terra
- Azure OpenAI deployment
- Dashed tile: MuleSoft openai from Exchange, shared by every project that references it

### Connection

Where and how the gateway reaches an agent, MCP server or LLM: URL, authentication and policies.

**When to use it:** One per upstream. Change URLs per environment with variables.

<figure markdown>
![Context edges between a broker and its agents](../assets/ui/network-v2-context-light.webp#only-light){ loading=lazy }
![Context edges between a broker and its agents](../assets/ui/network-v2-context-dark.webp#only-dark){ loading=lazy }
<figcaption>Context edges between a broker and its agents</figcaption>
</figure>

**Examples and details:**

- ${refundAgent.url} with PII detection inbound
- openai_connection with apiKey ${openai.apiKey}
- v2 LLM connection with OAuth 2.0 JWT bearer: the gateway signs a JWT with signingKey (a secret variable such as ${openai.signingKey}) and issuer, and trades it at the token endpoint for an access token
- MCP connection URL = server base without /mcp; Test connection calls exactly what the runtime calls
