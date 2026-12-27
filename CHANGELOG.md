# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-27

### Added

1. Continue blocks: customer MCP server (token and OAuth variants), AI Gateway model
   (`provider: openai`, `apiBase https://ai-hub.hitechcloud.vn/gateway/v1`), AI Gateway model MCP, the
   always-on rule `hitechcloud.md` and the nine skills from hitechcloud-skills v0.1.2 (unchanged).
2. `examples/config.yaml`, `examples/.env.example` and `scripts/install.py` (project, global, uninstall;
   copies blocks, never writes a secret).
3. CI: official `config-yaml` validator on every block, repository rules, real Continue CLI (`cn`) load
   test, vendored skills check, Agent Skills validator, public-content scan and gitleaks.

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-continue/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-continue/releases/tag/v0.1.0
