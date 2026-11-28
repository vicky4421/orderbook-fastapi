# Design

## Context

See `proposal.md` for the motivation and requirements. The project is a FastAPI backend for OrderBook following a strict layered architecture (`app/api/v1` routers -> `app/services` -> `app/repositories` -> `app/schemas`), using `uv` and Python 3.13+.

## Goals / Non-Goals

**Goals:**
- Implement `POST /api/v1/users/register` with robust Pydantic input validation.
- Securely hash passwords using `pwdlib` with Argon2.
- Provide an in-memory user repository interface so that switching to MongoDB later is seamless.
- Standardize responses using `APIResponse` and `APIError`.

**Non-Goals:**
- User login/authentication (JWT issuance) - out of scope for this change.
- Database persistence (MongoDB integration) - using in-memory store for now as requested.

## Decisions

- **Password Hashing Library**: Use `pwdlib` with the `argon2-cffi` backend. *Rationale*: Recommended modern industry standard for password hashing in Python, supported natively by FastAPI ecosystem tools.
- **Repository Pattern**: Implement an abstract interface / protocol for `UserRepository` backed by an `InMemoryUserRepository` singleton or dependency-injected instance. *Rationale*: Keeps business logic decoupled from storage, enabling drop-in replacement with a MongoDB repository later.
- **Error Handling**: Use custom exceptions handled globally in `app/main.py` to return standardized `APIError` responses (e.g., `UserAlreadyExistsException` -> 409 Conflict).

## Risks / Trade-offs

- **[Risk] In-memory persistence data loss on server restart** → *Mitigation*: Expected for in-memory development/test phase; MongoDB repository will replace it later without changing service/router layers.
- **[Risk] Username collision race conditions in concurrent in-memory store** → *Mitigation*: Use thread-safe locking (`threading.Lock`) within the in-memory repository implementation.
