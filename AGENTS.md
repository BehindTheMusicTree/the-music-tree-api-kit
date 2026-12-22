# Project guidance

This repository is no longer maintained and publishes no further releases. Make HTTP-layer
changes in [grow-the-music-tree-api](https://github.com/BehindTheMusicTree/grow-the-music-tree-api), under `packages/api-kit`, with tests in `tests/api_kit`.

`the-music-tree-api-kit` is an installable Django/DRF library for generic HTTP
infrastructure, consumed by Hear and Grow APIs. Keep consumer-specific models,
authentication and genre/tree logic out of this package. The sibling genre kit
builds on it.

Read `CONTRIBUTING.md` for setup, validation and releases. Work branches start
from and target `main` through a PR. Use the fixture app under `tests/` to exercise
abstract models and migrations; consumers own their concrete migrations.
PR titles are Conventional Commits: release-please derives versions and `CHANGELOG.md`
from them, so never edit the changelog by hand.

When reviewing changes, consult `.github/skills/code-review/SKILL.md` for
package-specific risks. Graphify is optional when installed and useful.
