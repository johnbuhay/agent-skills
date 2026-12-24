---
name: api-and-rfc-design
description: Design consistent REST/RPC APIs and write concise technical RFCs comparing architecture options and trade-offs. Use when designing new endpoints, schemas, system interfaces, or architecture proposals.
metadata:
  short_description: "Design consistent REST/RPC APIs and write concise technical RFCs."
  category: "Engineering"
---

# API & Technical RFC Design

Design predictable interfaces and document architectural decisions concisely so teams align quickly.

## Part 1: API Contract Rules

* **Predictable naming:** Use plural nouns (`/v1/skills`), lowercase `kebab-case` paths, and consistent JSON field casing.
* **Explicit error payloads:** Return a machine-readable `code`, human-readable `message`, and `trace_id` alongside accurate HTTP status codes (`400`, `401`, `403`, `404`, `409`, `422`, `429`, `500`).
* **Idempotency & pagination:** Make `PUT`/`DELETE` idempotent, support `Idempotency-Key` on mutating `POST` calls, and paginate list endpoints with cursors (`next_cursor`, `limit`).

## Part 2: Lightweight RFC Template

```markdown
## Context & Problem
Two sentences describing what is broken or missing and why solving it now matters.

## Goals & Non-Goals
- **Goal:** Measurable outcome in scope.
- **Non-Goal:** Explicitly out of scope.

## Options Considered
| Option | Pros | Cons / Risks |
| :--- | :--- | :--- |
| **Option A (Recommended)** | ... | ... |
| **Option B** | ... | ... |

## Proposed Design & Rollout
Key data model or API signature, migration steps, and rollback plan.
```
