# garrio-skills

Official multi-client plugins, agent skills, and remote MCP manifests for **Garrio** — agent-first commerce tools for founder-led Shopify stores.

Connect the personal AI you already pay for (Claude, ChatGPT, Google Gemini, Muse Code, Antigravity, Codex, Cursor, or VS Code) directly to live Shopify store truth with automatic preparation and server-enforced one-click human approvals.

- **Garrio Support (Production MCP — GA):** Callable today at `https://shopapp.garr.io/mcp/support`. Free ($0/mo, 100 conversations, pauses cleanly at 100, no credit card), Starter ($10/mo, 200 included + $0.10/extra), Professional ($500/mo, unlimited AI + 100 monthly conversations handled end-to-end by Garrio's trained human support team, $1.00/extra human conversation). Bring your own AI subscription separately — zero per-seat fees and zero per-resolution AI markups.
- **Garrio Marketing, Garrio: Order Fulfillment & Garrio Commerce Economics:** **Waitlist** (`https://garrio.ai/waitlist`) — no public production MCP endpoint yet. Support, Marketing, and Order Fulfillment run as separate dedicated Shopify apps with isolated permissions and billing; Commerce Economics does not yet have a standalone Shopify app.
- **Security & Compliance:** TAC CASA certified. TLS 1.3 in transit; zero AI model training on merchant emails, orders, or refunds; per-OAuth-grant rate limits.

## One-Command Plugin & Skill Installs

### Claude Code Plugin (MCP + Support Skill)

```bash
claude plugin marketplace add Garrio-Inc/garrio-skills
claude plugin install garrio-support@garrio
```

### Google Gemini CLI Extension

```bash
gemini extensions install https://github.com/Garrio-Inc/garrio-skills
```

### Meta Muse Code Plugin

```bash
muse plugins install https://github.com/Garrio-Inc/garrio-skills
muse plugins approve garrio-support
```

### OpenAI Codex & ChatGPT

- **Codex CLI:** Uses `.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json`, or run `codex mcp add garrio-support --url https://shopapp.garr.io/mcp/support && codex mcp login garrio-support`.
- **ChatGPT:** Packaged with `agent-plugins.org` v1.0.0 (`plugin.json` + `extensions["com.openai"]`). Connect via Apps & Connectors (`https://shopapp.garr.io/mcp/support`).

### Universal Agent Skills (`agentskills.io`)

Install directly from `https://garrio.ai` via Agent Skills Discovery (`/.well-known/agent-skills/index.json`):

```bash
npx skills add https://garrio.ai
```

Or install from this repository:

```bash
npx skills add Garrio-Inc/garrio-skills
```

## Included Skills

| Skill                            | Description                                                                                                                                                                                             | Canonical URL                                                                        |
| :------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------------------------------------------------------------- |
| `support-queue`                  | Connect via OAuth 2.1 (PKCE + CIMD), complete zero-touch onboarding, read threads + Shopify order context, prepare/send replies, close duplicates, coordinate teammate tasks, and manage staged refunds via Garrio Support MCP. | `https://garrio.ai/.well-known/agent-skills/support-queue/SKILL.md`                  |
| `support-kb`                     | Manage a Shopify store's Knowledge Base via Garrio Support MCP: triage validation flags, answer unanswered questions, decide suggestions, ground in live store policies, configure Brand Voice, and publish Help Center FAQs.    | `https://garrio.ai/.well-known/agent-skills/support-kb/SKILL.md`                     |
| `shopify-support-best-practices` | Vendor-neutral Shopify support operations playbook: P0–P4 triage matrix, WISMO and carrier exceptions, staged refund/chargeback escalation guardrails, duplicate hygiene, and prompt-injection defense.                        | `https://garrio.ai/.well-known/agent-skills/shopify-support-best-practices/SKILL.md` |

## Direct Remote MCP (Advanced / Custom Setup)

- **Endpoint:** `https://shopapp.garr.io/mcp/support` (Streamable HTTP, OAuth 2.1 + PKCE + CIMD)
- **Antigravity:** `agy mcp add garrio-support https://shopapp.garr.io/mcp/support`
- **Claude Code:** `claude mcp add --transport http --scope user garrio-support https://shopapp.garr.io/mcp/support`
- **All clients:** See `https://garrio.ai/connect` or `https://garrio.ai/setup.md`.

## License

MIT — Garrio, Inc. (`https://garrio.ai`)
