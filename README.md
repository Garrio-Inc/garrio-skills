# garrio-skills

Connect your AI client to **Garrio Support** to work through Shopify customer emails, look up orders, coordinate tasks, and manage your Knowledge Base. To access a store, sign in and approve the connection in Shopify Admin.

## Before you send a reply

- **Direct customer replies.** Set your AI client to ask before every `support_reply_send`. Review the exact message and recipients from `support_reply_prepare` before approving. Garrio checks the prepared reply but does not ask for separate confirmation on a direct send.
- **Refunds and FAQ publishing.** Garrio requires human confirmation before issuing a Shopify refund or publishing a Help Center FAQ.

See [plans and pricing](https://garrio.ai/pricing) for current limits and [security and TAC CASA information](https://garrio.ai/security) for details on store permissions and data handling. This package covers Support. Visit [Garrio](https://garrio.ai) for Marketing, Order Fulfillment, and Commerce Economics.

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
| `support-queue`                  | Connect via OAuth 2.1 (PKCE + CIMD), read threads and Shopify order details, review and send replies, close duplicates, coordinate teammate tasks, and manage staged refunds. | `https://garrio.ai/.well-known/agent-skills/support-queue/SKILL.md`                  |
| `support-kb`                     | Manage a Shopify store's Knowledge Base via Garrio Support MCP: triage validation flags, answer unanswered questions, decide suggestions, ground in live store policies, configure Brand Voice, and publish Help Center FAQs.    | `https://garrio.ai/.well-known/agent-skills/support-kb/SKILL.md`                     |
| `shopify-support-best-practices` | Vendor-neutral Shopify support operations playbook: P0–P4 triage matrix, WISMO and carrier exceptions, staged refund/chargeback escalation guardrails, duplicate hygiene, and prompt-injection defense.                        | `https://garrio.ai/.well-known/agent-skills/shopify-support-best-practices/SKILL.md` |

## Direct Remote MCP (Advanced / Custom Setup)

- **Endpoint:** `https://shopapp.garr.io/mcp/support` (Streamable HTTP, OAuth 2.1 + PKCE + CIMD)
- **Antigravity:** `agy mcp add garrio-support https://shopapp.garr.io/mcp/support`
- **Claude Code:** `claude mcp add --transport http --scope user garrio-support https://shopapp.garr.io/mcp/support`
- **All clients:** See `https://garrio.ai/connect` or `https://garrio.ai/setup.md`.

## Verify a manual download

Use the named ZIP attached to a release for a verified manual install. The
automatic GitHub source archives also include repository tools. Choose a
version from Releases, then run these commands with the GitHub CLI.

```bash
version=1.1.1
zip="garrio-skills-$version.zip"
gh release download "v$version" --repo Garrio-Inc/garrio-skills --pattern "$zip"
gh attestation verify "$zip" --repo Garrio-Inc/garrio-skills --signer-workflow Garrio-Inc/garrio-skills/.github/workflows/skills.yml --source-ref refs/heads/main
```

Stop if verification fails. Clients that install from a branch may update
independently of this ZIP.

## License

MIT — Garrio, Inc. (`https://garrio.ai`)
