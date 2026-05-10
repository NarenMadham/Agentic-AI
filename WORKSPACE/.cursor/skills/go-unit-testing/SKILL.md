---
name: go-unit-testing
description: Guides unit and repository testing for Go services. Use when writing or reviewing Go tests, choosing between testify and Ginkgo, mocking SQL or platform interfaces, updating mocks, or deciding what behavior to cover in backend repos.
---

# Go Unit Testing

Guide for writing tests in Go backend repositories, with conventions tailored to this service. Prefer behavior-focused tests that follow the layer-specific patterns already used in the repo.

## Project Conventions

- Keep tests next to production code in `*_test.go` files.
- Use `snake_case` file names to match the repo style.
- Prefer standard `testing` with `testify` for handlers, services, utilities, and config packages.
- Repository packages may use `Ginkgo` + `Gomega` + `sqlmock` when that is already the established pattern.
- Reuse shared helpers such as `src/test/helpers/assertionHelper.go` when they add signal.

## Choose the Test Style

| Area | Preferred style | Notes |
|------|------------------|-------|
| `entity/*`, `services/*`, `server/*`, `config/*` | `testing` + `testify` + `t.Run` | Prefer table-driven tests for success, validation, and failure cases |
| `repository/*` with existing suites | `Ginkgo` + `Gomega` + `sqlmock` | Match the existing suite instead of mixing styles |
| HTTP client utilities | `testing` + `httpmock` | Mock outbound calls at the HTTP boundary |
| Platform/common-lib interfaces | `gomock` or generated mocks | Regenerate mocks when interfaces change |

## What to Test

Test behavior that matters to callers and operators:

- Happy path and contract shape
- Validation failures and bad input
- Error propagation and status mapping
- Empty, nil, and boundary cases
- Transaction, query, or external-call failure paths
- Context-sensitive behavior, timeouts, or cancellation where applicable

Do not add low-value tests that only restate private implementation details or assert on log strings unless logs are the contract.

## Mocking Guidance

- Use `sqlmock` for repository tests that validate SQL, rows, or transaction behavior.
- Use `gomock` or generated mocks for package interfaces, especially platform-common-lib dependencies.
- Use `httpmock` for outbound HTTP clients.
- Only use monkey patching when the surrounding package already relies on it and there is no cleaner seam available.
- If an interface changes, run `make update-mocks`.

## Patterns

### Table-driven test

```go
func TestHandleGetThing(t *testing.T) {
	tests := []struct {
		name           string
		input          string
		expectedStatus int
	}{
		{name: "valid request", input: "123", expectedStatus: http.StatusOK},
		{name: "missing id", input: "", expectedStatus: http.StatusBadRequest},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Arrange dependencies, execute the handler/service, then assert behavior.
		})
	}
}
```

### Repository suite pattern

When a repository package already has `sqlmock_suite_test.go`, keep new tests in that suite and continue using `BeforeEach`, `AfterEach`, and `ExpectationsWereMet()`.

## Commands

- `make test` runs race-enabled tests with coverage across `./src/...` excluding `src/test/...`.
- `make update-mocks` regenerates mockery output under `src/test/mocks`.
- `make docker-lint` is the repo-standard isolated lint command.
- For targeted work, `go test ./src/path/to/package -run TestName -v` is fine when you only need a narrow check.

## Validation Checklist

- [ ] The test style matches the package's existing convention
- [ ] New behavior and failure paths are covered
- [ ] Assertions focus on returned behavior, state, or externally visible effects
- [ ] Mock expectations are meaningful and not overspecified
- [ ] Repository tests verify SQL/transaction behavior when relevant
- [ ] Interface changes include updated generated mocks

## Instructions for the Agent

1. Read nearby tests before adding new ones and match the existing style in that package.
2. Prefer table-driven tests for handlers and services unless the package already uses a different structure.
3. In repository packages, preserve existing Ginkgo/Gomega/sqlmock suite patterns rather than introducing ad hoc test styles.
4. Suggest `make test` as the default verification path and `make update-mocks` whenever interface changes affect mocks.
