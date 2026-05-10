---
description: Security baseline — always applied to prevent credential leaks and banned patterns
alwaysApply: true
globs: "**/*"
---

# Security Baseline

## Credentials & Secrets

- Never hardcode API keys, tokens, passwords, or credentials in source files
- Never commit `.env` files containing real secrets; use `.env.example` with placeholder values
- Use environment variables or a secrets manager (e.g. HashiCorp Vault) for all sensitive values
- If a secret is detected in a diff or suggestion, stop and flag it before proceeding

## Banned Patterns

- No `eval()` or `new Function(string)` with dynamic input
- No SQL or query construction by concatenating untrusted input
- No shell or system command execution with unsanitized user-controlled input
- No outbound URLs, redirects, or callback targets accepted without validation or allow-listing

## Dependencies

- Do not suggest adding a new dependency without checking whether the Go standard library or an existing project dependency already covers the use case
- Flag any dependency that has known critical CVEs at the time of suggestion
