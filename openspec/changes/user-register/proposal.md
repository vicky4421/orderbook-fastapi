# Proposal

## Why

OrderBook requires a secure user registration endpoint (`POST /api/v1/users/register`) to allow new users (owners or staff) to register accounts. This is the foundational authentication/user-management building block for the backend service.

## What Changes

- Introduce `POST /api/v1/users/register` endpoint under `/api/v1/users`.
- Implement user input validation using Pydantic schemas (username required, unique, lowercase, trimmed; name required, trimmed; shop_name required, trimmed; password required, min 8 chars, hashed with pwdlib Argon2; optional email and contact_number; role defaulting to 'owner').
- Implement secure password hashing using `pwdlib` with Argon2.
- Implement an in-memory user repository to support clean decoupling and future swapping to MongoDB.
- Return standardized `APIResponse` on success (201 Created) without exposing `password_hash`, and standardized `APIError` on failure (409 Conflict for duplicate username, 422 for validation errors).

## Capabilities

### New Capabilities
- `users`: User account management, registration, and repository abstraction.

### Modified Capabilities
- None.

## Impact

- New API endpoint: `POST /api/v1/users/register`
- New dependencies: `pwdlib` (with argon2-cffi) for secure password hashing.
- New internal modules: user schemas, user service, user repository (in-memory), user API router, custom exception handlers.
