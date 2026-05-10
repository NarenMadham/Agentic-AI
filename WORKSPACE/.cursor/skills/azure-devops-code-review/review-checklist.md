# Review Checklist

## Review Philosophy

This checklist is a lens, not a script. It exists to structure judgment, not replace it.

**The target of every finding is the new code only.** Existing code is context — use it freely to understand what the new code is doing and whether it fits, but do not raise findings against code that wasn't changed unless the new code actively makes an existing problem worse.

**Conventions are not optional.** If the surrounding code does something a particular way, new code must follow that pattern unless there is a deliberate and documented reason to diverge. "It works" is not a reason. Consistency is a feature.

**Every finding should answer: so what?** A finding without a stated consequence is noise. Say why it matters — to correctness, to the user, to the team, to the next developer who reads this code.

---

## Business & Requirements

*Read the linked work item before reading the diff. The code is judged against the business contract, not in the abstract.*

- [ ] The implementation actually solves the problem described in the linked work item — not a cousin of it
- [ ] Acceptance criteria are met, not just partially satisfied
- [ ] Business scenarios the work item didn't anticipate are either handled correctly or explicitly noted as out of scope
- [ ] Any customer-visible behavior change (response shape, error message, data, timing) is intentional and mentioned in the PR description
- [ ] Changes that touch billing, data retention, tenancy boundaries, permissions, or compliance are flagged — even if the author didn't flag them
- [ ] The scope matches what was asked for — over-delivery and under-delivery are both worth a comment
- [ ] The PR description explains *why*, not just *what*

---

## Architecture & Layering

*Before flagging an architectural issue, verify whether the pattern already exists elsewhere. Flag it if the new code introduces or meaningfully extends it — not if it merely follows precedent.*

- [ ] No direct DB or infrastructure calls from HTTP handlers unless that is the established package pattern
- [ ] Responsibilities are in the correct layer (service, repository, domain)
- [ ] No circular dependencies introduced
- [ ] New abstractions are justified — no over-engineering for a single use case
- [ ] Public API surface is minimal and intentional
- [ ] Breaking changes to shared contracts are flagged explicitly
- [ ] The approach matches how similar problems are solved in this codebase — divergence must have a reason worth stating
- [ ] New patterns introduced here will be livable at scale — consider what happens when five more developers follow this example
- [ ] Blast radius is accounted for: callers of changed interfaces or behavior are not silently broken or subtly affected

---

## Correctness

- [ ] Logic handles all expected inputs and edge cases
- [ ] Null / empty / zero / negative cases are handled
- [ ] Concurrency: shared state is protected; no race conditions
- [ ] No off-by-one errors in loops or index math
- [ ] Return values and error states are checked at every call site
- [ ] Goroutines, background work, or async paths are coordinated safely; no fire-and-forget where callers need guarantees
- [ ] The new code behaves consistently with how the rest of the call chain handles the same scenarios — check end-to-end, not just the diff

---

## Security & Auth

- [ ] Inputs are validated and sanitized before use
- [ ] No sensitive data (keys, passwords, PII) in logs, responses, or code
- [ ] Authorization checks occur before returning data, not just in upstream callers or clients
- [ ] SQL / query parameters are parameterized, not concatenated
- [ ] External URLs or redirects are validated
- [ ] New endpoints have appropriate auth policies applied
- [ ] Secrets come from config/vault — not hardcoded
- [ ] Auth and permission logic matches the pattern established in sibling endpoints — diverging from it is a flag, not a style note

---

## Reliability & Error Handling

- [ ] Returned errors are handled at appropriate boundaries, not swallowed or replaced with generic failures
- [ ] Error responses return meaningful, consistent shapes
- [ ] Retries and timeouts are configured for external calls
- [ ] Resources (rows, bodies, files, transactions, locks) are closed or released correctly
- [ ] Logging includes enough context to diagnose failures in production
- [ ] Error handling style matches the surrounding code — if sibling packages return typed errors or error results, new code should do the same

---

## Tests

*Read nearby tests before writing findings about test quality. Understand the conventions in the existing test project first.*

- [ ] New behavior is covered by unit or integration tests
- [ ] Edge cases and failure paths have test coverage, not just happy paths
- [ ] Tests are testing behavior, not implementation details
- [ ] Mocks/stubs are appropriate — not hiding real integration concerns
- [ ] Deleted or changed behavior has corresponding test updates
- [ ] Test structure, naming, and setup follow the conventions in the existing test project

---

## Performance

*Before flagging a performance concern, check whether the same pattern exists in surrounding code and whether the new code makes the exposure meaningfully worse.*

- [ ] No N+1 query patterns introduced
- [ ] Large collections are paginated or streamed, not loaded whole
- [ ] Expensive operations are not in hot loops
- [ ] Caching is used appropriately and invalidated correctly
- [ ] No unnecessary blocking on hot paths, especially around I/O, DB work, or external service calls

---

## Deployment & Operational Readiness

*For this section, reach into the codebase: check the migration history, look at how feature flags are registered, find where config values are consumed. Don't judge deployment readiness from the diff alone.*

- [ ] DB migrations are included if schema changes were made, and are backward-compatible with the currently deployed version
- [ ] New config values, environment variables, or secrets are documented and accounted for in all environments
- [ ] Risky or large surface-area changes are behind a feature flag
- [ ] No coordinated multi-service deploy is required without it being explicitly called out in the PR description
- [ ] Logging and observability are sufficient to confirm the feature is working correctly in production after deploy
- [ ] The change can be rolled back safely — or if it cannot, that is explicitly stated

---

## Code Quality

- [ ] Names (variables, methods, classes) clearly describe purpose
- [ ] Methods/functions have a single, clear responsibility
- [ ] No dead code, commented-out blocks, or TODO left without a ticket
- [ ] Duplication is minimized — shared logic is extracted where it already exists in the codebase
- [ ] Configuration values are not magic numbers scattered in code
- [ ] **Changes follow existing conventions in the file/module** — if the rest of the file uses a particular pattern, style, or structure, new code must conform unless there is a deliberate and documented reason to diverge
- [ ] The code reads as if it belongs here — same vocabulary, same idioms, same level of abstraction as its neighbors

---

## PR Hygiene

- [ ] Related work items are linked
- [ ] Breaking changes are called out in the description
- [ ] No unrelated changes mixed into the PR
- [ ] The scope of the change matches what the linked work item describes — scope creep and under-delivery are both worth flagging
