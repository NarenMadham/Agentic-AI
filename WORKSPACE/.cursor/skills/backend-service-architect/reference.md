# Backend Service Architecture Reference

Detailed reference for the `backend-service-architect` skill, tailored to this repository.

## Repository Shape

```text
src/
├── main.go
├── server/                  # HTTP lifecycle, router, middleware, health
├── entity/                  # Handler/controller layer
│   ├── model/               # Request/response structs
│   └── utils/               # Decode and validation helpers
├── services/                # Business logic and orchestration
├── repository/              # SQL, GORM, and data access
├── docs/                    # go-swagger endpoint definitions
├── config/                  # Config loading and request context
├── errors/                  # Shared service and API error shapes
└── utils/                   # Shared helpers and HTTP clients
```

## Key Paths

- `src/main.go` wires startup and server boot.
- `src/server/router.go` maps routes to handlers.
- `src/entity/survey/controller.go` is a representative handler/controller package.
- `src/services/survey/` shows service interfaces plus implementation.
- `src/repository/survey/` shows repository interfaces, SQL/GORM patterns, and tests.
- `src/entity/utils/decoder.go` handles request decoding and validation.
- `src/server/utilities/base_handler.go` centralizes common response helpers.
- `src/docs/` plus `api/swagger.yaml` define the HTTP contract.

## Common Decisions

### Where should new logic live?

- **Request parsing, validation, HTTP mapping**: `entity/*` or `entity/utils`
- **Business rules, coordination, branching logic**: `services/*`
- **Queries, inserts, transactions, external persistence concerns**: `repository/*`
- **Shared DTOs or payload structs**: `entity/model/*`
- **Cross-cutting config and request-scoped values**: `config/*`

### What needs a companion update?

| Change | Usually update |
|-------|-----------------|
| New endpoint or response shape | `src/docs/*`, `api/swagger.yaml`, handler tests |
| New query or persistence path | repository tests, SQL/GORM expectations, maybe migration scripts |
| New service dependency | `interface.go`, generated mocks, service tests |
| New config value or secret | config loader, env docs, deployment notes |

## Go and Repo Conventions

- Prefer clear package boundaries over large utility packages.
- Keep file names in `snake_case`.
- Use interfaces at seams that need mocking or multiple implementations.
- Prefer explicit error handling and consistent error translation.
- Carry context and transaction/correlation identifiers through call chains.

## Verification Commands

- `make test`
- `make docker-lint`
- `make update-mocks`
- `make validate-swagger`
