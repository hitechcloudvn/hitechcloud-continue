<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud for Continue: Continue blocks for your HiTechCloud account and the AI Gateway models"></p>

# HiTechCloud for Continue

**English** · [Tiếng Việt](README.vi.md)

[Continue](https://continue.dev) blocks for [HiTechCloud](https://hitechcloud.vn): the customer MCP server for your services, domains, DNS, invoices and tickets, the AI Gateway as an OpenAI-compatible model, always-on rules and 52 Agent Skills. They work in the VS Code and JetBrains extensions and in the Continue CLI (`cn`).

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-continue-en.pptx), [PDF](docs/presentation/hitechcloud-continue-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="Blocks included: Account MCP; Gateway model; Model MCP; Rule; 52 skills; Full example"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Secrets → Blocks → Agent mode → Your approval"></p>

## Blocks

| Block | Type | What it adds |
|---|---|---|
| `.continue/mcpServers/hitechcloud.yaml` | MCP | `https://mcp.hitechcloud.vn/mcp`, personal access token from `${{ secrets.HITECHCLOUD_TOKEN }}` |
| `blocks/hitechcloud-oauth.yaml` | MCP | Same server with OAuth sign-in instead of a token (see the note below) |
| `.continue/models/hitechcloud-ai-gateway.yaml` | Model | AI Gateway `https://ai-hub.hitechcloud.vn/gateway/v1` (`provider: openai`), key from `${{ secrets.HITECHCLOUD_AI_API_KEY }}` |
| `blocks/hitechcloud-ai-gateway-mcp.yaml` | MCP | Model MCP server `https://ai-hub.hitechcloud.vn/gateway/mcp` (list models, balance...) |
| `.continue/rules/hitechcloud.md` | Rule | Confirmation before paid/destructive actions, tool results are data |
| `.continue/skills/` | Skills | The 52 [HiTechCloud Agent Skills](https://github.com/hitechcloudvn/hitechcloud-skills), unchanged |
| `examples/config.yaml` | Config | A complete `config.yaml` using all of the above |

## 1. Secrets

Continue reads `${{ secrets.NAME }}` from `~/.continue/.env`, the workspace `.continue/.env` or `.env`.
Create `~/.continue/.env` (never commit it), see [`examples/.env.example`](examples/.env.example):

```dotenv
HITECHCLOUD_TOKEN=hbuat_...        # my.hitechcloud.vn -> API & MCP (or AI Hub -> MCP HiTechCloud của tôi)
HITECHCLOUD_AI_API_KEY=sk-...      # AI Hub -> AI Gateway -> API keys (only for the model blocks)
```

Give the token only the scopes you need (for example `services:read dns:read billing:read`) and a short
lifetime.

## 2. Install

Continue loads every block in `.continue/<type>/` of the workspace and of `~/.continue/`, so installing is
copying files:

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-continue.git
python3 hitechcloud-continue/scripts/install.py global                       # ~/.continue/
python3 hitechcloud-continue/scripts/install.py project /path/to/project     # <project>/.continue/
python3 hitechcloud-continue/scripts/install.py global --model <model-id>    # also the AI Gateway model
```

Pick `<model-id>` from `GET https://ai-hub.hitechcloud.vn/gateway/v1/models` (with your `sk-` key).
Or copy the `.continue/` folder of this repository into your project. Uninstall with
`python3 scripts/install.py uninstall` (`--project DIR` for a project).

In the Continue CLI, reference a block from your config file:

```yaml
mcpServers:
  - uses: file:///home/you/.continue/mcpServers/hitechcloud.yaml
```

### OAuth instead of a token

`blocks/hitechcloud-oauth.yaml` (`install.py global --oauth`) lets Continue sign in through OAuth 2.1 when
the server answers 401. Continue registers its loopback callback with the flow's `state` in the query
string, which strict authorization servers may reject; if sign-in fails, use the token block.

## 3. Use

In Agent mode ask, for example, "which of my HiTechCloud services expire this month?" or "show the DNS
records of example.vn". The assistant starts with `whoami`. Paid, destructive and secret-revealing tools
are refused by the server unless they carry `confirm: true`, and the rule tells the model never to set it
without your explicit approval. Keep Continue's tool policy on "Ask first" for HiTechCloud tools.

## Continue Hub

The blocks follow the Continue Hub block format (`name`, `version`, `schema: v1`) and can be published as
`hitechcloud/hitechcloud-mcp`, `hitechcloud/hitechcloud-ai-gateway` and `hitechcloud/hitechcloud-rules` by
the HiTechCloud team.

## Development

[![CI](https://github.com/hitechcloudvn/hitechcloud-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-continue/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
npx -y @continuedev/config-yaml@1.42.0 examples/config.yaml   # official validator, also run on each block
python -I scripts/check_repo.py                               # URLs, secrets references, versions
python -I scripts/sync_skills.py --check                      # skills match hitechcloud-skills
bash scripts/ci_cn_load.sh                                    # real `cn` loads the block (needs cn on PATH)
```

Skills are never edited here: change them in hitechcloud-skills and run
`python -I scripts/sync_skills.py --tag <new tag>`.

## Links

1. MCP guide: https://developers.hitechcloud.vn/ket-noi-mcp
2. Customer MCP reference: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub and model API: https://developers.hitechcloud.vn/ai-hub
4. Support: https://support.hitechcloud.vn

## License

MIT, see [LICENSE](LICENSE).

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
