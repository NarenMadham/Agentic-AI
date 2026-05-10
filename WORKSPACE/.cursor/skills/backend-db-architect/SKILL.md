---
name: backend-db-architect
description: Writes and updates Liquibase formatted SQL and changelog XML for database changes in this repository. Use when a requirement changes tables, columns, enums, indexes, constraints, views, triggers, permissions, seed data, or release changelog wiring, especially when the user mentions Liquibase, schema changes, changelogs, or rollout safety.
---

# Backend DB Architect

Write database changes for this repo using its existing Liquibase structure and naming conventions. Prefer safe, reviewable migrations that preserve compatibility during rollout.

## Quick Start

When a requirement needs a database change:

1. Read the requirement and identify the schema, data, view, trigger, or permission impact.
2. Inspect nearby Liquibase files and match the repo's style before proposing or implementing anything.
3. Decide whether the change belongs in `tables`, `views`, `triggers`, `master_data`, `permissions`, or `database_setup`.
4. Create or update Liquibase formatted SQL and, if needed, add the include entry in `sql/changelogs/v0.0.0/rel_v0.0.0.xml`.
5. Call out rollout risks, compatibility concerns, and any required application follow-up.

## Repo Conventions

- Root changelog: `sql/dbchangelog.xml`
- Release changelog: `sql/changelogs/v0.0.0/rel_v0.0.0.xml`
- Liquibase SQL lives under `sql/changelogs/v0.0.0/liquibase/`
- Files start with `--liquibase formatted sql`
- Changesets typically use `--changeset <author>:<number> context:dev and qa and rel`
- New SQL files should match the numbering and naming pattern of nearby files in the same category

## Workflow

### 1. Understand the change

Extract:
- What object changes: schema, table, column, enum, index, constraint, view, trigger, seed data, permission
- Whether the change is additive, transitional, or destructive
- Whether dependent views, triggers, or seed/config data must also change
- Whether the app and DB may roll out separately

If the requirement is ambiguous, clarify before writing migrations.

### 2. Inspect local patterns first

Before writing anything:
- Read the nearest existing files in the same Liquibase category
- Match quoting, capitalization, schema naming, and object naming already used there
- Match the local changeset author and numbering style
- Check whether an existing unreleased SQL file should be extended instead of creating a new one

Prefer consistency with this repo over generic Liquibase examples.

### 3. Choose the right file strategy

Use these defaults:
- Structural schema changes: `liquibase/tables`
- Views and reporting projections: `liquibase/views`
- Trigger, function, or procedure work: `liquibase/triggers`
- Seed, lookup, or backfill rows: `liquibase/master_data`
- Grants and access updates: `liquibase/permissions`

If one requirement spans multiple categories, split the work and include files in a safe order in `rel_v0.0.0.xml`.

### 4. Write safe migrations

Prefer:
- Additive changes before destructive ones
- Transitional rollouts for renames or non-null changes on populated tables
- Explicit view recreation when base objects change
- Idempotent patterns such as `IF NOT EXISTS` when surrounding files already use them

Be cautious with:
- Dropping or renaming objects used by existing code
- Large updates that may lock busy tables
- Changes that require synchronized app and DB deployment

### 5. Update changelog wiring

When a new SQL file is created:
- Add the matching `<include>` entry to `sql/changelogs/v0.0.0/rel_v0.0.0.xml`
- Keep it in the right category section and sequence
- Preserve the existing relative include style

Do not change `sql/dbchangelog.xml` unless the release file structure itself changes.

## Output Format

Use this format when proposing DB work:

```markdown
# Database Change Proposal

## Requirement
[Short restatement]

## Liquibase Plan
- [SQL file(s) to create or update]
- [Whether `rel_v0.0.0.xml` changes]
- [Dependent views, triggers, permissions, or seed data]

## Rollout Notes
- [Compatibility, locking, sequencing, and migration concerns]

## Assumptions
- [Any inferred details]
```

## Validation Checklist

- [ ] The correct Liquibase category folder was chosen
- [ ] SQL uses `--liquibase formatted sql`
- [ ] Changesets match nearby author and numbering conventions
- [ ] New files follow the local numbered descriptive naming pattern
- [ ] New files are included in `sql/changelogs/v0.0.0/rel_v0.0.0.xml` when needed
- [ ] Dependent views, triggers, permissions, and seed data were considered
- [ ] Risky or destructive operations are explicitly called out

## Additional Resources

- For repo-specific conventions and decision rules, see [reference.md](reference.md)
