## Purpose

Documentation of form fields, validation rules, HTTP methods, and submission behavior for PostForm, RegistrationForm, and Login forms.

## Requirements

### Requirement: PostForm uses POST method
The system SHALL accept blog post creation via POST request to `/create/`.

#### Scenario: Successful post creation
- **WHEN** user submits POST to `/create/` with valid title and body
- **THEN** system creates post and redirects to post detail page

#### Scenario: Missing required fields
- **WHEN** user submits POST to `/create/` with empty title or body
- **THEN** system returns form with error messages announced to screen readers

### Requirement: PostForm validates title length
The system SHALL reject post titles that are empty or exceed 200 characters.

#### Scenario: Title too short
- **WHEN** user submits POST with empty title
- **THEN** system returns form with "This field is required" error and aria-describedby pointing to error

#### Scenario: Title too long
- **WHEN** user submits POST with title exceeding 200 characters
- **THEN** system returns form with length error and aria-describedby pointing to error

### Requirement: RegistrationForm uses POST method
The system SHALL accept user registration via POST request to `/register/`.

#### Scenario: Successful registration
- **WHEN** user submits POST to `/register/` with valid username, email, password1, password2
- **THEN** system creates user, logs in, and redirects to `/`

#### Scenario: Missing email
- **WHEN** user submits POST to `/register/` without email
- **THEN** system returns form with "This field is required" error and aria-describedby pointing to error

### Requirement: RegistrationForm validates password match
The system SHALL reject registration when passwords do not match.

#### Scenario: Passwords don't match
- **WHEN** user submits POST with password1 and password2 that differ
- **THEN** system returns form with password mismatch error and aria-describedby pointing to error

### Requirement: RegistrationForm validates unique username
The system SHALL reject registration when username already exists.

#### Scenario: Duplicate username
- **WHEN** user submits POST with existing username
- **THEN** system returns form with "already exists" error and aria-describedby pointing to error

### Requirement: Login uses POST method
The system SHALL accept user login via POST request to `/login/`.

#### Scenario: Successful login
- **WHEN** user submits POST to `/login/` with valid credentials
- **THEN** system logs in and redirects to `/`

#### Scenario: Invalid credentials
- **WHEN** user submits POST with wrong username or password
- **THEN** system returns form with "invalid credentials" error and aria-describedby pointing to error

### Requirement: Forms redirect after successful submission
All forms SHALL redirect to appropriate page after successful POST submission.

#### Scenario: Post form redirect
- **WHEN** user successfully creates post
- **THEN** system redirects to `/post/<pk>/`

#### Scenario: Registration redirect
- **WHEN** user successfully registers
- **THEN** system redirects to `/`

#### Scenario: Login redirect
- **WHEN** user successfully logs in
- **THEN** system redirects to `/`
