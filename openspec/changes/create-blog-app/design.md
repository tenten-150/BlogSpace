## Context

BlogSpace is a freshly scaffolded Django 6.0.6 project with no application code. The `config/` project package exists with default settings, but no apps, models, views, or templates have been created. The project needs a foundational blog app and database schema to support user registration, login, and blog post CRUD operations.

## Goals / Non-Goals

**Goals:**
- Create a `blog` Django app with proper structure (models, views, templates, URLs)
- Define a `Post` model with title, body, author (FK to User), and timestamps
- Implement user authentication (registration, login, logout)
- Follow AGENTS.md conventions: business logic in `services.py`, queries in `selectors.py`
- Create base templates and static file structure
- Register models in Django admin

**Non-Goals:**
- REST API endpoints (future change)
- Rich text editing or media uploads (future change)
- User profiles or avatars (future change)
- Comments or reactions (future change)
- Advanced search or filtering (future change)

## Decisions

**Decision 1: Use Django's built-in authentication system**
- Rationale: Django's auth provides user creation, login, logout, and password hashing out of the box. No need to build custom auth for a basic blog.
- Alternatives considered: Custom user model with django-allauth - rejected due to complexity for initial implementation.

**Decision 2: Single `blog` app rather than separate `posts` and `accounts` apps**
- Rationale: For a simple blog, a single app keeps the structure manageable. The app will contain both post and auth views. Can be split later if needed.
- Alternatives considered: Separate `posts` and `accounts` apps - rejected for initial simplicity.

**Decision 3: Template-based views rather than API-first**
- Rationale: The AGENTS.md mentions templates and warns about view logic mixed into templates, suggesting a template-based approach. API can be added later.
- Alternatives considered: DRF API-first - rejected because AGENTS.md doesn't mention DRF and templates are implied.

**Decision 4: Use SQLite for development**
- Rationale: Django's default SQLite configuration is already set up. No database setup required.
- Alternatives considered: PostgreSQL - rejected for development simplicity.

**Decision 5: Follow AGENTS.md conventions for services/selectors pattern**
- Rationale: AGENTS.md explicitly requires business logic in `services.py` and queries in `selectors.py`. This separates concerns and makes code testable.
- Alternatives considered: Putting logic directly in views - rejected due to AGENTS.md constraints.

## Risks / Trade-offs

- **Risk**: Single app may become unwieldy as features grow → **Mitigation**: Keep services/selectors well-organized; can split into multiple apps later
- **Risk**: Template-based approach limits API capabilities → **Mitigation**: API endpoints can be added in a future change
- **Risk**: Built-in auth views may be too basic → **Mitigation**: Can customize templates and forms as needed
