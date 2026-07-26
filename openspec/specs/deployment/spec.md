# Deployment

## Purpose

Configuration and tooling for deploying BlogSpace to production environments.

## Requirements

### Requirement: Environment variables for sensitive configuration
The system SHALL read SECRET_KEY, DEBUG, ALLOWED_HOSTS, and DATABASE_URL from environment variables.

#### Scenario: SECRET_KEY from environment
- **WHEN** SECRET_KEY environment variable is set
- **THEN** Django uses that value for SECRET_KEY

#### Scenario: SECRET_KEY missing in production
- **WHEN** SECRET_KEY environment variable is not set and DEBUG is False
- **THEN** Django raises an ImproperlyConfigured error

#### Scenario: DEBUG from environment
- **WHEN** DEBUG environment variable is set to "True" or "1"
- **THEN** Django sets DEBUG to True

#### Scenario: DEBUG defaults to True
- **WHEN** DEBUG environment variable is not set
- **THEN** Django sets DEBUG to True (standard Django convention for development)

#### Scenario: ALLOWED_HOSTS from environment
- **WHEN** ALLOWED_HOSTS environment variable is set as comma-separated list
- **THEN** Django parses it into a list of allowed hostnames

#### Scenario: DATABASE_URL from environment
- **WHEN** DATABASE_URL environment variable is set
- **THEN** Django configures database using dj-database-url parser

#### Scenario: SQLite fallback for development
- **WHEN** DATABASE_URL environment variable is not set
- **THEN** Django uses SQLite database for local development

### Requirement: Production application server
The system SHALL use Gunicorn with gthread worker class for production serving.

#### Scenario: Gunicorn configuration
- **WHEN** application runs in production
- **THEN** Gunicorn serves the application with gthread worker class

#### Scenario: Worker configuration
- **WHEN** Gunicorn starts
- **THEN** it uses sensible default worker count (2-4 workers)

### Requirement: WhiteNoise static file serving
The system SHALL use WhiteNoise for static file compression and caching.

#### Scenario: WhiteNoise middleware active
- **WHEN** application runs in production
- **THEN** WhiteNoise middleware serves static files with compression

#### Scenario: Static files compressed
- **WHEN** WhiteNoise serves static files
- **THEN** files are compressed with gzip/brotli

#### Scenario: Static files cached
- **WHEN** WhiteNoise serves static files
- **THEN** appropriate cache headers are set

### Requirement: Render deployment configuration
The system SHALL include Render deployment configuration files.

#### Scenario: render.yaml exists
- **WHEN** project is deployed to Render
- **THEN** render.yaml defines the service configuration

#### Scenario: build.sh exists
- **WHEN** Render builds the project
- **THEN** build.sh installs dependencies, runs collectstatic, and applies migrations

### Requirement: Media storage documentation
The system SHALL document that media storage is not required.

#### Scenario: No media uploads
- **WHEN** project is deployed
- **THEN** documentation states no user-uploaded media exists

#### Scenario: Media storage guidance
- **WHEN** documentation is read
- **THEN** it recommends external object storage if uploads are added later

### Requirement: Production configuration tests
The system SHALL include tests for production configuration validation.

#### Scenario: Settings test
- **WHEN** production settings are tested
- **THEN** environment variable handling is validated

#### Scenario: Deployment check
- **WHEN** Django deployment checks run
- **THEN** no critical issues are found

### Requirement: Deployment documentation
The system SHALL include deployment instructions in README.md.

#### Scenario: Local production testing
- **WHEN** developer reads README.md
- **THEN** instructions for running locally with production settings are provided

#### Scenario: Render deployment steps
- **WHEN** developer reads README.md
- **THEN** step-by-step Render deployment instructions are provided
