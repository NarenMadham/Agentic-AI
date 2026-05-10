# Sample Cursor Team Rule

Copy the rule text below into your Cursor **Team Rules** dashboard. Adjust the clone path (`~/.shared-agents`) if your team uses a different location.

> **One-time setup:** `git clone https://gitlab.connectwisedev.com/ai-toolkit/shared-agents.git ~/.shared-agents`
>
> **Keep current:** `cd ~/.shared-agents && git pull`

---

## Rule text (copy and paste into Cursor Team Rules)

```
---
description: ConnectWise shared AI skills, agents, commands, and rules
alwaysApply: false
globs:
  - "**/*.go"
  - "**/*.sql"
  - "**/*.yml"
  - "**/*.yaml"
  - "**/*.md"
---

When helping with coding or architecture tasks, consult the shared ConnectWise AI toolkit
cloned at **~/.shared-agents** before answering. Navigate it as follows:

## Folder structure

- `agents/` — persona `.md` files with YAML frontmatter (`name`, `displayName`, `description`, `scope`, optional `skills`)
  - Top-level files (e.g. `agents/critique.md`) are **cross-cutting** — apply to any domain
  - Subdirectory files (e.g. `agents/backend/`) are **domain-specific**
- `skills/<domain>-<name>/` — deep domain knowledge; **always read `SKILL.md` first**
  - `SKILL.md` is the entry point for every skill
  - Only read `reference.md` or other supplemental files when `SKILL.md` explicitly instructs you to
- `commands/` — slash-command instructions (flat, no subdirectories); invoked with `/command-name`
- `rules/` — `.md` / `.mdc` files with YAML frontmatter (`globs`, `alwaysApply`); always-on constraints

## How to use

1. **Agent** — check `agents/` (recursively) for a persona that matches the current task domain; read and apply it
2. **Skills** — check `skills/` for applicable `<domain>-<name>/SKILL.md` files; read `SKILL.md` first, then supplemental files only if instructed
3. **Commands** — when the user invokes `/command-name`, find and follow `commands/<command-name>.md`
4. **Rules** — apply rule files from `rules/` where their `globs` match the current file(s)

Local project rules in `.cursor/rules/` always take precedence over shared-agents rules.

## Skill naming convention

Skills follow `<domain>-<name>` flat naming:
- `backend-*` — APIs, services, repositories, architecture
- `go-*` — Go-specific testing or implementation guidance
- `devops-*` — CI/CD, GitLab, infrastructure

## Available skills (current)

| Skill directory | When to use |
|-----------------|-------------|
| `backend-service-architect` | Service boundaries, API design, repository layering, config and rollout decisions |
| `go-unit-testing` | Go test patterns, testify, Ginkgo, sqlmock, mocks, and repo test conventions |
| `devops-gitlab-ci` | GitLab CI/CD pipeline patterns for CW repos |

Browse `~/.shared-agents/skills/` directly for the live catalogue.
```

---

## Customisation notes

- Change `~/.shared-agents` to the path where your team clones this repo
- Adjust `globs:` to focus the rule on the file types your team works with most
- Set `alwaysApply: true` if you want the rule active for every chat turn, not just coding tasks — but note this increases token usage
- Add repo-specific rules under `.cursor/rules/` in your product repo; they always take precedence
