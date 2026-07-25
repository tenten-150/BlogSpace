## Why

BlogSpace is a Django project skeleton with no application code. The core functionality—user registration, login, and blog post CRUD—needs a foundational app and database schema to exist before any features can be built.

## What Changes

- Create a `blog` Django app with models, views, templates, and URLs
- Define the database schema: `Post` model with title, body, author (FK to User), timestamps
- Wire up user authentication (registration, login, logout) using Django's built-in auth
- Create base templates and static file structure
- Register models in Django admin
- Follow AGENTS.md conventions: business logic in `services.py`, queries in `selectors.py`

## Capabilities

### New Capabilities

- `blog-posts`: Core blog post functionality—models, CRUD operations, author filtering, and templates
- `user-auth`: User registration, login, and logout using Django's built-in authentication system

### Modified Capabilities

<!-- No existing specs to modify -->

## Impact

- New app directory: `blog/` with models, views, templates, admin, services, selectors, tests
- Database: New tables for `Post` model (migrations required)
- URLs: App routes added to `config/urls.py`
- Settings: `blog` added to `INSTALLED_APPS` in `config/settings.py`
- Dependencies: No new packages needed (Django's built-in auth is sufficient)
