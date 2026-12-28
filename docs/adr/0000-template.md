# ADR XXXX: [Short Title]

- **Status:** Proposed | Accepted | Superseded | Deprecated
- **Date:** YYYY-MM-DD

## Context

Describe the problem, operational constraints, and relevant threat or data quality considerations.

## Decision

State the architectural or engineering decision clearly and concisely.

## Alternatives Considered

- **Option A:** Brief summary and reason not chosen.
- **Option B:** Brief summary and reason not chosen.

## Trust Boundaries & IAM

Document trust boundaries, input validation requirements, least-privilege assumptions, and data redaction expectations. For local-only components, note explicitly that no cloud IAM credentials are required.

## Rollback

Describe how to revert this decision safely without losing auditability or corrupting local state.
