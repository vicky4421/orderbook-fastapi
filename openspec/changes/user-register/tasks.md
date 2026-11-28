# Tasks

## 1. Setup & Dependencies

- [ ] 1.1 Add `pwdlib` and `argon2-cffi` dependencies to `pyproject.toml` and verify installation with `uv sync`
- [ ] 1.2 Create directory structure for models, schemas, repository, service, and routers under `src/app/`

## 2. Red Phase (Tests)

- [ ] 2.1 Write pytest tests covering successful registration, duplicate username conflict (409), validation errors (422), and input normalization (lowercase/trim) in `tests/test_users_register.py`
- [ ] 2.2 Run pytest to confirm all tests fail (Red Phase), and save failing test output to `evidence/red_test_output.txt`

## 3. Green Phase (Implementation)

- [ ] 3.1 Implement Pydantic user registration request and response schemas in `src/app/schemas/user.py`
- [ ] 3.2 Implement thread-safe in-memory user repository in `src/app/repositories/user_repository.py`
- [ ] 3.3 Implement user registration service with pwdlib Argon2 password hashing and duplicate username checks in `src/app/services/user_service.py`
- [ ] 3.4 Implement FastAPI router for `POST /api/v1/users/register` and global exception handlers in `src/app/api/v1/users.py` and `src/app/main.py`
- [ ] 3.5 Run pytest to verify all tests pass (Green Phase), and save passing test output to `evidence/green_test_output.txt`

## 4. Verify (Revert) Phase

- [ ] 4.1 Temporarily revert user creation logic in `src/app/services/user_service.py`, run pytest to confirm tests fail, and save output to `evidence/revert_test_output.txt`
- [ ] 4.2 Restore user creation logic and verify pytest tests pass again, saving output to `evidence/final_test_output.txt`

## Workflow follow-up

- Archive the change after review requirements are satisfied.
