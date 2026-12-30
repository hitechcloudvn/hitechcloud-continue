<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Continue"></p>

# HiTechCloud for Continue: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Continue blocks for your HiTechCloud account and the AI Gateway models.

Download: [PowerPoint](hitechcloud-continue-en.pptx) · [PDF](hitechcloud-continue-en.pdf)

## Copy blocks instead of writing YAML

| Before | With this project |
| --- | --- |
| Write each MCP and model block from the docs | Ready blocks land in .continue/ with one command |
| Keys sit in the configuration file | Blocks reference secrets kept in ~/.continue/.env |
| One setup per editor | The same files serve VS Code, JetBrains and cn |

## Blocks included

<img src="images/features-en.png" alt="Account MCP; Gateway model; Model MCP; Rule; 52 skills; Full example">

## How the pieces connect

<img src="images/flow-en.png" alt="Secrets → Blocks → Agent mode → Your approval">

## What is in the repository

| Part | What it does |
| --- | --- |
| .continue/ | MCP server, model, rule and skills in Continue's layout |
| blocks/ | The OAuth variant and the AI Gateway model MCP |
| examples/ | config.yaml and .env.example |
| scripts/install.py | Global or project install, and uninstall |

## Set it up

1. Create a token with only the scopes you need
2. Put it in ~/.continue/.env
3. Run install.py global
4. Open Agent mode and ask about your services

```bash
git clone --depth 1 \
  https://github.com/hitechcloudvn/hitechcloud-continue.git
cd hitechcloud-continue

# secrets live in ~/.continue/.env
#   HITECHCLOUD_TOKEN=hbuat_...
#   HITECHCLOUD_AI_API_KEY=sk-...

python3 scripts/install.py global
python3 scripts/install.py project /path/to/project
```

## Good to know

- **Token is the safe default.** OAuth in Continue may be refused by strict servers; use the token block if it fails
- **Not on Continue Hub yet.** The blocks follow the Hub format and wait for HiTechCloud to publish them
- **Model use is billed.** AI Gateway calls are charged to your AI Hub wallet

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-continue-en.pdf)
