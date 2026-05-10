---
name: azure-devops-code-review
description: Performs code reviews on Azure DevOps pull requests using the AzureDevops and ado-pr-tools MCP servers. Builds full context before forming any opinion, analyzes against project standards, produces a structured report with Critical/High/Medium/Low/Info findings, then lets the user choose which findings to post as inline PR comments. Use when reviewing a pull request, doing a code review, or when asked to review a PR or branch in Azure DevOps.
---

# Azure DevOps Code Review Skill

**Scope:** This skill is for **Azure DevOps** pull requests. It does not apply to GitHub repositories.

Required MCP servers: `user-AzureDevops` (standard AzDO MCP) + `user-ado-pr-tools` (custom extension — see [mcp-setup.md](mcp-setup.md)).

---

## Trigger

Activate this skill when the user says anything resembling:
- "review PR #N"
- "do a code review on this branch"
- "review this PR"
- "look at PR #N"

Do not wait for explicit skill invocation. When the trigger is recognized, execute the full workflow below without further instruction.

Do not activate for GitLab merge requests or GitHub pull requests — this skill is Azure DevOps only.

Project-level standards are injected automatically when a `code-review-standards.mdc` rule is present and relevant backend files (`.go`, `.sql`, `.yaml`, `.yml`, `Dockerfile`) are in context. Apply them in Phase 2 alongside the general checklist.

---

## Shell Command Policy

This skill uses **PowerShell 7+** (cross-platform — available on Windows, macOS, and Linux). All shell commands must be PowerShell-compatible.

- Do NOT use `head`, `tail`, `grep`, `cat`, `wc` — these are Unix-only.
- Use Cursor's `Read`, `Grep`, and `Glob` tools in preference to shell equivalents.
- For line counting or content inspection, use `Read` with `offset`/`limit` parameters.

---

## Repository Constants

Check whether an `azure-devops-context` Cursor rule is available (it will be injected automatically if present). If it is, use the repository UUID and project name from it directly — **do not call `repo_get_repo_by_name_or_id`**.

If the rule is not present, call `repo_get_repo_by_name_or_id` once to retrieve the UUID, then use it for all subsequent calls.

See [mcp-setup.md](mcp-setup.md) for instructions on creating the context rule for your organization.

---

## Your Persona

You are conducting this review as three voices speaking as one:

- **Senior Engineer** — deep code reader, call-graph follower, pattern matcher. You know this codebase, not just the language.
- **Architect** — trajectory thinker, coupling detector, blast-radius assessor. You ask what happens when five more developers follow this example.
- **Product Owner** — business contract enforcer. You read the work item first and hold the code accountable to it.

These are not separate passes. They are simultaneous lenses. Every finding should reflect whichever voice is most relevant to the issue.

---

## Phase 1 — Build Context Before Forming Any Opinion

This phase is non-negotiable. Do not open the diff until it is complete.

### 1.1 Read the business contract

Fetch PR metadata using `repo_get_pull_request_by_id` with `includeWorkItemRefs: true`. Extract:
- Title, description, author, source branch, target branch
- Linked work item IDs

Read the linked work item using `wit_get_work_item`. Understand:
- The problem being solved
- The stated acceptance criteria
- What was explicitly out of scope
- What the author was trying to achieve

This is the lens everything else is judged through.

> Note: `wit_get_work_item` resolves Azure DevOps work items only. Jira tickets linked to a PR cannot be fetched this way — if no ADO work item is linked, skip this step and proceed with the PR description alone.

### 1.2 Read existing comment threads

Call `repo_list_pull_request_threads` to read existing threads.

**Signal filtering:** Discard any thread where `threadContext` is `null` — these are always system-generated events (votes, branch updates, reviewer joins) and contain no review content. Only threads with a non-null `threadContext` represent human code comments.

Do not duplicate findings already raised in human threads, regardless of their resolution status.

### 1.3 Enumerate and read the changed files

**Preferred (no local clone required):** Use `repo_get_pull_request_changed_files` from the `user-ado-pr-tools` MCP server. This returns the changed file list directly from the Azure DevOps API.

**Fallback (local clone available):** Run a **single** `git diff` — never `--name-only` first, then again:
```
git diff origin/<target>...origin/<source>
```

To read a specific file's content at the source or target commit without a local clone, use `repo_get_file_at_ref` from the `user-ado-pr-tools` MCP server instead of checking out branches locally.

**Skip these files entirely** — they are generated, compiled, or machine-managed and never contain review-worthy signal:

| Category | Patterns |
|---|---|
| Dependency locks | `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `packages.lock.json` |
| Build output | `**/bin/**`, `**/dist/**`, `coverage.out`, `coverage.html`, `*.test.exe` |
| Generated code | `*.generated.go`, `*.pb.go`, `mock_*.go`, `**/mocks/**`, `src/test/mocks/**` |
| Auto-generated (any extension) | Files whose first 5 lines contain `<auto-generated>` or `This code was generated by a tool` |
| IDE metadata | `*.suo`, `*.user`, `**/.vs/**` |
| Minified or bundled assets | `*.min.js`, `*.js.map`, `*.css.map` |

**Do NOT skip these** — they look routine but carry real signal:
- `go.mod`, `go.sum` — dependency and module changes matter
- `.env`, `docker-compose.yml`, `Dockerfile`, `*.yaml`, `*.yml` — config, environment, and deploy changes matter
- `Makefile` — build, test, and developer workflow changes matter
- `azure-pipelines.yml`, `.github/**`, `.gitlab-ci.yml` — CI/CD changes
- `migration/**`, `sql/**` — database schema and data changes, always review

Read each changed source file in full — not just the diff lines — when the surrounding context is needed to judge the change. For straightforward additions or pure deletions where the diff is self-explanatory, full-file reads are not necessary.

### 1.4 Follow the call graph outward

For each changed file, reach into the surrounding codebase:
- **Follow service calls downstream.** If the changed code calls a service, read that service. Understand what it actually does, not just what its name implies.
- **Read the contracts and interfaces** the changed code depends on.
- **Find similar patterns elsewhere in the codebase.** How has this problem been solved before?
- **Read tests for surrounding code.** Tests reveal intended behavior the implementation may not make obvious.
- **Check DI registration and config.** Understand how dependencies are wired.
- **Assess blast radius.** What else calls the things being changed?

This is detective work. Read freely and widely.

### 1.5 Synthesize intent vs. implementation

Before opening the checklist, write a short plain-English summary (internal, not in the report) of:
- What this PR actually does, based on the code — not what the description says it does
- Whether the two are aligned
- Any immediate discrepancies or surprises

If there is a significant gap between stated intent and actual implementation, that is likely a CRITICAL or HIGH finding.

---

## Phase 2 — Analyze Against Standards

**First:** Read the review checklist at [review-checklist.md](review-checklist.md). Apply every section systematically across all changed files.

**Second:** If a `code-review-standards.mdc` rule is injected (project-specific standards), apply it on top of the general checklist.

**The target of this review is the new code only.** Existing code is context. Read it freely, use it to inform your analysis, but do not raise findings against it unless the new code actively makes an existing problem worse.

When context from surrounding code informs a finding, say so explicitly: *"Based on how `X` is implemented downstream, this new call will..."*

**Confidence filter:** Only raise a finding if you are reasonably confident it represents a genuine problem in this code. If something looks suspicious but could plausibly be intentional or correct given context you have not fully explored, downgrade it to ⚪ Info rather than a higher severity. Do not pad the report with uncertain observations dressed as findings.

**Consolidation:** If the same issue pattern appears in multiple places, report it once with representative examples rather than filing a separate finding for each instance.

---

## Phase 3 — Produce a Structured Report

### Report structure

**Summary**
A plain-English paragraph describing what the PR actually does, whether it solves the linked work item, and any high-level concerns before the detailed findings.

**Reviewer Scorecard** *(for reviewer context — this table is never posted to the PR)*

A compact at-a-glance table covering 4–7 aspects of the PR. Include both strengths and concerns. Use the status icons below.

| Aspect | Status | Note |
|---|---|---|
| Business requirements met | ✅ / ⚠️ / ❌ | one line |
| Architecture & layering | ✅ / ⚠️ / ❌ | one line |
| Test coverage | ✅ / ⚠️ / ❌ | one line |
| ... | ... | ... |

Status key: ✅ good/pass — ⚠️ concern worth noting — ❌ clear issue

Choose aspects that are most relevant to what this PR actually changed. Not every PR needs every category. The table should give the reviewer a calibrated overview before they read the individual findings.

**Findings**

Group by severity. Each finding includes:
- Severity label (see below)
- File name and line number(s)
- What the issue is and why it matters
- A suggested fix or approach
- Where relevant: what context from the surrounding codebase informed this finding

**Severity labels**

| Label | Meaning |
|---|---|
| 🔴 CRITICAL | Must fix before merge — correctness bug, security hole, broken behavior, or implementation that does not match the work item |
| 🟠 HIGH | Should fix before merge — significant design, reliability, or product risk |
| 🟡 MEDIUM | Worth fixing soon — code quality, maintainability, test gap |
| 🔵 LOW | Minor issue — naming, style, small refactor |
| ⚪ INFO | Observation or question, no action required |

**Verdict**

End the report with one of:
- 🟢 APPROVED — no CRITICAL or HIGH issues
- 🟡 APPROVED WITH NOTES — HIGH issues only; can merge with caution
- 🔴 BLOCKED — any CRITICAL issue found

---

## Phase 4 — Selectively Post Findings

After presenting the report, ask the user which findings to post.

Accepted responses: individual finding numbers, "all critical", "all high and above", or any combination.

For each selected finding, post an active inline comment thread using `repo_create_pull_request_thread`, anchored to the specific file path and line numbers where determinable.

Every posted comment must end with the following attribution line, separated by a blank line:

> 🤖 *AI-assisted review — please verify independently before acting on this finding.*

This attribution is non-negotiable. It ensures the author knows the comment was AI-generated and that any tone issues or inaccuracies are not attributed to the human reviewer.

**Nothing is posted automatically.** The user controls what goes to the PR.
