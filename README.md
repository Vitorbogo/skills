# skills

Vitor Bogo's Claude Code skills, published as a plugin marketplace. Each skill is
its own plugin, so you install only the ones you want.

## Plugins

| Plugin | What it does |
|---|---|
| `auditing-agent-text` | Audits agent-facing text (`CLAUDE.md`, `AGENTS.md`, skills, rules), turns enforceable rules into lints or tests, and prunes the rest with an ablation eval. |
| `check-comments` | Removes comments that carry no facts and shortens padded ones. Scoped to the current PR or branch diff. |
| `make-pr-easy-to-review` | Tidies a PR for review: commit history, description, and reviewer notes, without changing behavior. |
| `thermos` | Strict reviews of a branch's diff, run as slash commands: `/thermos:thermo-nuclear-review` (bugs, security, breaking changes), `/thermos:thermo-nuclear-code-quality-review` (maintainability), and `/thermos:thermos`, which runs both as parallel subagents and merges their findings. |
| `vault-memory` | Uses a folder of linked markdown notes (an Obsidian vault works) as long-term agent memory. Ships a `vault` skill, a `/vault-memory:setup-vault <path>` command, and hooks that keep a generated `INDEX.md` up to date. |

## Install

```
/plugin marketplace add Vitorbogo/skills
/plugin install check-comments@vitorbogo-skills
```

Repeat `/plugin install` for each plugin you want, then run `/reload-plugins`.
To pull later changes: `/plugin marketplace update vitorbogo-skills`.

## Layout

Each plugin lives in `skills/<name>/` with a `.claude-plugin/plugin.json` and is
listed in `.claude-plugin/marketplace.json`. A single-skill plugin keeps its
`SKILL.md` at the root. A plugin with several skills puts them in
`skills/<skill>/` and lists them in its `plugin.json`. Subagents go in
`agents/`. `python3 scripts/validate_marketplace.py` checks that it all agrees.

## License

MIT. See [LICENSE](LICENSE).
