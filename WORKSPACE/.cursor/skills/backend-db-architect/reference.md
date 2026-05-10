# Backend DB Architect Reference

Detailed reference for the `backend-db-architect` skill, tailored to this repository's Liquibase layout.

## Repository Shape

Primary changelog files:
- `sql/dbchangelog.xml`
- `sql/changelogs/v0.0.0/rel_v0.0.0.xml`

Primary Liquibase folders:
- `sql/changelogs/v0.0.0/liquibase/database_setup`
- `sql/changelogs/v0.0.0/liquibase/tables`
- `sql/changelogs/v0.0.0/liquibase/views`
- `sql/changelogs/v0.0.0/liquibase/triggers`
- `sql/changelogs/v0.0.0/liquibase/master_data`
- `sql/changelogs/v0.0.0/liquibase/permissions`

## Observed Conventions

### Changelog wiring

- `sql/dbchangelog.xml` includes the release changelog.
- `sql/changelogs/v0.0.0/rel_v0.0.0.xml` includes category SQL files directly with relative `<include>` entries.
- New database work usually means updating `rel_v0.0.0.xml`, not `dbchangelog.xml`.

### SQL style

Typical file structure:

```sql
--liquibase formatted sql

--changeset author.name:1 context:dev and qa and rel
...
```

Observed patterns:
- Quoted schemas, tables, and columns are common.
- Files may contain multiple related changesets for one feature area.
- Some files use `IF NOT EXISTS`; match nearby files rather than forcing it everywhere.
- View changes often use `DROP VIEW IF EXISTS` followed by `CREATE OR REPLACE VIEW`.
- I did not find an established rollback convention in the current Liquibase SQL files, so do not invent rollback blocks unless the surrounding area already uses them or the user explicitly requests them.

### Naming and numbering

Observed examples:
- `tables/0009_SLI_schema_Maintenance_Tables.sql`
- `tables/0010_SLI_FeatureFlags_Enhancement.sql`
- `tables/0013_SLI_Exception_Schema.sql`
- `views/0016_SLI_schema_LocationSurveyDataEntry_Completed_Views.sql`

Guidance:
- Match the numbering scheme used in the target category folder.
- Use descriptive file names tied to the affected domain or feature.
- Prefer the capitalization pattern already used near the files you are editing.
- For changeset authors, reuse the style seen in neighboring files, such as `souvik.misra`, `madham.naren`, or `suhas.gund`.

## Category Selection

### Use `tables` when:
- Creating or altering schemas
- Creating or altering tables
- Adding or changing columns
- Adding indexes or constraints
- Creating enums or types used by table structures

### Use `views` when:
- Creating a new view
- Rebuilding a view because a base table changed
- Updating reporting or projection views

### Use `triggers` when:
- Creating or updating trigger functions
- Adding procedures or DB-side automation
- Updating triggers because a table contract changed

### Use `master_data` when:
- Inserting lookup values
- Adding seed or configuration rows
- Backfilling static or semi-static reference data

### Use `permissions` when:
- Granting privileges
- Updating schema/table/view access

### Use `database_setup` only when:
- Changing foundational DB setup concerns such as schemas, users, or extensions that belong with initial environment setup

## Safety Rules

### Prefer additive rollouts

Use this order when compatibility matters:
1. Add new schema objects
2. Backfill or seed data if needed
3. Update dependent views or triggers
4. Let application code adopt the new shape
5. Remove old objects only in a later safe step if necessary

### Renames

Avoid direct renames unless coordinated deployment is safe. Prefer staged compatibility:
1. Add the new column or object
2. Backfill from the old one
3. Update application reads and writes
4. Remove the old shape later

### Non-null changes on populated tables

Prefer:
1. Add a nullable column or a safe default
2. Backfill existing rows
3. Enforce `NOT NULL` later if needed

### View dependencies

If a table or column used by a view changes:
- inspect dependent views
- update or recreate them using the local pattern
- preserve column names expected by application queries

### Large updates

Call out risk when a migration may:
- lock busy tables
- rewrite many rows
- require long-running data backfills
- depend on precise deploy ordering

## Practical Decision Flow

Use this mental model:

```text
Requirement
-> affected DB objects
-> target Liquibase category
-> SQL file changes
-> rel_v0.0.0.xml include changes
-> dependent views/triggers/permissions/data updates
-> rollout notes
```

## Final Checks

Before finishing a DB change proposal or implementation, verify:
- The right category folder was chosen
- The SQL file header and changeset format match nearby files
- Any new file is included in `sql/changelogs/v0.0.0/rel_v0.0.0.xml`
- Quoting and capitalization match local conventions
- Dependent views, triggers, permissions, and seed data were considered
- Risky rollout details are explicit
- Assumptions are stated clearly
