## ADDED Requirements

### Requirement: User registration
The system SHALL allow new users to register with username, email, and password.

#### Scenario: Successful registration
- **WHEN** a user submits the registration form with valid data
- **THEN** a new User account is created and the user is logged in

#### Scenario: Registration with existing username
- **WHEN** a user submits registration with a username that already exists
- **THEN** the form displays an error and no account is created

### Requirement: User login
The system SHALL allow registered users to log in with username and password.

#### Scenario: Successful login
- **WHEN** a user submits valid credentials
- **THEN** they are authenticated and redirected to the post list page

#### Scenario: Invalid credentials
- **WHEN** a user submits invalid credentials
- **THEN** the login form displays an error and the user remains on the login page

### Requirement: User logout
The system SHALL allow authenticated users to log out.

#### Scenario: Successful logout
- **WHEN** an authenticated user clicks the logout link
- **THEN** they are logged out and redirected to the login page

### Requirement: Authentication required for post creation
The system SHALL require authentication to access the post creation page.

#### Scenario: Unauthenticated access to create page
- **WHEN** an unauthenticated user visits the post creation URL
- **THEN** they are redirected to the login page with next parameter

### Requirement: Auth templates exist
The system SHALL provide templates for login, registration, and logout pages.

#### Scenario: Login template exists
- **WHEN** a user visits the login page
- **THEN** they see a form with username and password fields

#### Scenario: Registration template exists
- **WHEN** a user visits the registration page
- **THEN** they see a form with username, email, password, and confirm password fields
