# garrio-skills

Official multi-client plugins, agent skills, and remote MCP manifests for **Garrio — Commerce Tools for Agents** on Shopify.

- **Garrio Support Tools:** **Live Now (GA)** at `https://shopapp.garr.io/mcp/support` (Free $0/mo, Starter $10/mo, Professional $500/mo including Garrio's trained human support team).
- **Marketing, Fulfillment & Commerce Economics:** **Waitlist** (`https://garrio.ai/waitlist`).
- **Compliance:** TAC CASA certified.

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
| `support-queue`                  | Connect via OAuth 2.1 (PKCE + CIMD), complete zero-touch onboarding, read threads + Shopify order context, prepare/send replies, close duplicates, and manage staged refunds via Garrio Support MCP.    | `https://garrio.ai/.well-known/agent-skills/support-queue/SKILL.md`                  |
| `shopify-support-best-practices` | Vendor-neutral Shopify support operations playbook: P0–P4 triage matrix, WISMO and carrier exceptions, staged refund/chargeback escalation guardrails, duplicate hygiene, and prompt-injection defense. | `https://garrio.ai/.well-known/agent-skills/shopify-support-best-practices/SKILL.md` |

## Direct Remote MCP (Advanced / Custom Setup)

- **Endpoint:** `https://shopapp.garr.io/mcp/support` (Streamable HTTP, OAuth 2.1 + PKCE + CIMD)
- **Antigravity:** `agy mcp add garrio-support https://shopapp.garr.io/mcp/support`
- **Claude Code:** `claude mcp add --transport http --scope user garrio-support https://shopapp.garr.io/mcp/support`
- **All clients:** See `https://garrio.ai/connect` or `https://garrio.ai/setup.md`.

## License

MIT — Garrio, Inc. (`https://garrio.ai`)
