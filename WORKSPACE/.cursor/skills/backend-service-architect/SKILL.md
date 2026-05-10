---
name: backend-service-architect
description: Provides backend architecture guidance for Go services. Use when designing APIs, handlers, services, repositories, database changes, config flows, or package boundaries in backend repos.
---

# Backend Service Architect

Guide backend architecture decisions using a layered service model: transport at the edge, business logic in services, and persistence or external I/O behind repository or infrastructure boundaries.

## Quick Start

When planning a backend change:

1. Identify the entry point: HTTP handler, worker, scheduled job, or utility package.
2. Decide which package owns the behavior: `entity`, `services`, `repository`, `config`, or shared utility.
3. Keep validation and request decoding at the edge.
4. Keep orchestration and business rules in services.
5. Keep SQL, external calls, and storage details behind repository or infrastructure seams.
6. Check whether the change affects API contracts, swagger docs, config, migrations, or rollout safety.

## Layering Guidance

| Layer | Responsibility | Typical repo paths |
|------|----------------|--------------------|
| Transport | Decode requests, validate inputs, map service errors to HTTP responses | `src/entity/*`, `src/server/*`, `src/entity/utils` |
| Service | Business rules, orchestration, transactions, cross-repository coordination | `src/services/*` |
| Repository | SQL, GORM, storage, external data access | `src/repository/*`, `src/repository/utils` |
| Shared contracts | DTOs, error types, config, request context | `src/entity/model`, `src/errors`, `src/config` |
| API contract | Swagger docs and endpoint descriptions | `src/docs`, `api/swagger.yaml` |

## Repo-Specific Patterns

- Handlers in this repo live under `src/entity/<domain>` rather than a top-level `handlers/` package.
- Common seams are `interface.go` files in service and repository packages.
- Package-level function variables may be used in handlers to make service calls swappable in tests.
- Validation commonly flows through `src/entity/utils/decoder.go`.
- Shared response helpers live under `src/server/utilities`.

## Architecture Checklist

- [ ] The change belongs in the chosen layer and does not bypass service or repository boundaries
- [ ] Request validation happens before business logic or data access
- [ ] Errors are translated consistently for callers
- [ ] Context, transaction IDs, and timeouts are preserved where needed
- [ ] New config or secrets are documented and consumed through config packages
- [ ] Schema or contract changes include migration and compatibility thinking
- [ ] Logging and observability are sufficient for production diagnosis

## Output Format for Proposals

```markdown
# [Feature] Backend Architecture Proposal

## Entry Point
[Handler, job, worker, or utility]

## Package Ownership
[Which packages change and why]

## Data and Control Flow
[Request -> service -> repository/external call]

## Contracts and Persistence
[DTOs, swagger, config, migrations, schema impacts]

## Risks and Rollout
[Backward compatibility, flags, deployment concerns]
```

## Additional Resources

- For repo-specific examples and package map: [reference.md](reference.md)
