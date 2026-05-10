---
description: Backend coding standards for Go services — layering, naming, error handling, configuration, and testing rules
globs:
  - "**/*.go"
  - "**/*.sql"
  - "**/*.yaml"
  - "**/*.yml"
  - "**/Dockerfile"
  - "Makefile"
alwaysApply: false
---

# Backend Coding Standards

## Go

- Prefer explicit types and clear names over clever abstractions
- Use `camelCase` for variables and `snake_case` for file names to match the repo conventions
- Keep grouped `var` declarations together near the top of the function when practical
- Avoid `any`-style patterns via `interface{}` unless the boundary truly requires it; prefer concrete types or narrow interfaces
- Avoid `reflect` and `unsafe` unless there is a strong, documented reason

## Layering

- Keep HTTP handlers thin: decode, validate, call a service, and map the result to an HTTP response
- Put business rules and orchestration in `src/services/*`
- Keep SQL, GORM, and persistence details in `src/repository/*` or repository utilities
- Shared request/response models belong in `src/entity/model/*`
- Reuse existing helpers for decoding, validation, and response writing before adding new patterns

## Errors and Context

- Handle errors explicitly and return enough context for callers to act on them
- Match surrounding error patterns such as typed service errors or shared error-result helpers
- Do not swallow errors or replace specific failures with vague generic messages
- Preserve `context.Context`, transaction IDs, and request-scoped metadata through call chains when applicable
- Do not log secrets, credentials, tokens, or sensitive payloads

## Database and Configuration

- Parameterize queries; never build SQL with untrusted string concatenation
- Keep schema or data changes in `migration/` or `sql/` when required by the change
- Route new config through the existing config packages and environment-backed properties
- Do not hardcode secrets or environment-specific values in source files

## Imports and Package Design

- Group imports as standard library, third-party, then internal packages
- Prefer small package seams and interfaces at boundaries that need mocking or alternate implementations
- Extend existing package structure before introducing a new top-level package

## Tests

- Keep tests adjacent to the code under test in `*_test.go` files
- Match the package's existing style: `testing` + `testify` for most handlers/services, `Ginkgo`/`Gomega`/`sqlmock` where repository suites already use them
- Update generated mocks when interface changes require it
- Run `make test` for behavioral verification and `make docker-lint` for repo-standard linting
