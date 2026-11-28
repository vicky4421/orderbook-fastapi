# Project Instructions — OrderBook Backend (FastAPI)

## Repository Scope
- This repository (`orderbook-fastapi`) contains **only the Python FastAPI backend** for OrderBook.
- The React + TypeScript frontend lives in a separate sibling repository and communicates with this service over REST (`/api/v1/...`).

## Engineering Lifecycle (Spec-Driven + Builder/Checker TDD)
We follow a strict 6-phase lifecycle: **Spec -> Plan -> Build -> Verify -> Release -> Operate**.

### Non-Negotiable Rules
1. **Specs, Not Prompts:** Never write or modify application code under `app/` unless an approved OpenSpec proposal exists in `openspec/changes/`.
2. **Scope Boundary:** Only create or edit files explicitly named in the active OpenSpec change. Do not invent extra endpoints or refactor unrelated files.
3. **Red-Green-Revert TDD:**
   - **Red Phase:** Write `pytest` tests from the spec acceptance criteria *before* implementing `app/` code. Run `pytest` and save failing output to `evidence/`.
   - **Green Phase:** Implement the minimal production code in `app/` to make all tests pass. Save passing output to `evidence/`.
   - **Verify (Revert) Phase:** As an independent reviewer, revert the core fix in `app/`, run `pytest` to confirm the tests catch the regression (fail again), save output to `evidence/`, and restore the fix.
4. **Evidence or It Is Not Done:** Never claim tests pass or a task is complete without running `pytest` and saving the terminal output in `evidence/`.
5. **Risk Map & Human Gates:**
   - **High Risk (Requires Human Approval before merge):** Authentication, JWT token signing/verification, password hashing, user roles, and database mutations.
   - **Low Risk:** Formatting, docstrings, and read-only health endpoints.

## Architecture Conventions
- Python 3.13+ managed exclusively with `uv` (`uv run pytest`, `uv run uvicorn app.main:app --reload`).
- Keep routers (`app/api/v1/`) thin: validate inputs via Pydantic schemas (`app/schemas/`), delegate business logic to services (`app/services/`), and inject dependencies via `Depends()`.
- Standardized error responses (`{"success": false, "message": "...", "errors": [...]}`) using custom exceptions handled in `app/main.py`.