# Spec Delta

## Purpose

Provides secure user account registration functionality with validation, password hashing, and repository abstraction.

## ADDED Requirements

### Requirement: User Registration API endpoint
The system SHALL provide a `POST /api/v1/users/register` endpoint to register new users with validated inputs, storing the user securely with an Argon2 password hash.

#### Scenario: Successful user registration
- **WHEN** a client sends a POST request to `/api/v1/users/register` with valid username, name, shop_name, and password (min 8 chars)
- **THEN** the system creates the user in the repository, hashes the password using Argon2, and returns a 201 Created response containing the standardized APIResponse with user details excluding password_hash

#### Scenario: Duplicate username conflict
- **WHEN** a client sends a POST request to `/api/v1/users/register` with a username that already exists in the repository
- **THEN** the system rejects the request and returns a 409 Conflict status with a standardized APIError response

#### Scenario: Validation error for missing or invalid fields
- **WHEN** a client sends a POST request to `/api/v1/users/register` with missing required fields or invalid format (e.g., password less than 8 characters)
- **THEN** the system rejects the request and returns a 422 Unprocessable Entity status with standardized validation error details

### Requirement: User Input Normalization
The system SHALL normalize registered user fields by converting usernames to lowercase and trimming whitespace from username, name, and shop_name.

#### Scenario: Automatic field normalization
- **WHEN** a client registers a user with uppercase characters in the username or leading/trailing whitespace in username, name, or shop_name
- **THEN** the system normalizes the username to lowercase and trims whitespace across username, name, and shop_name before persistence
