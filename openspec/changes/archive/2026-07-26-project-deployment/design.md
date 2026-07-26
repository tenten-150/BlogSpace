## Context

BlogSpace is a Django blog application currently configured for local development with hardcoded SECRET_KEY, DEBUG=True, and SQLite database. The application needs to be deployed to Render as a production service. The current setup is insecure and unsuitable for production use.

## Goals / Non-Goals

**Goals:**
- Secure configuration using environment variables for sensitive values
- Production-ready application server (Gunicorn with gthread worker)
- Efficient static file serving with WhiteNoise
- Render deployment configuration (render.yaml, build.sh)
- Clear documentation for local production testing and Render deployment
- Production configuration validation tests

**Non-Goals:**
- Media file storage (no user uploads currently)
- CI/CD pipeline configuration
- Monitoring/logging setup beyond Django defaults
- Database migrations beyond production readiness

## Decisions

### 1. Environment Variables for Configuration

**Decision**: Use `os.environ.get()` for SECRET_KEY, DEBUG, ALLOWED_HOSTS, and DATABASE_URL.

**Rationale**: Standard Django practice for production. Render provides environment variables natively. Keeps secrets out of version control.

**Behavior**:
- `DEBUG`: Defaults to `True` (Django convention). Set to `False` in production.
- `SECRET_KEY`: Uses insecure fallback when `DEBUG=True` (safe for development). Raises `ImproperlyConfigured` when `DEBUG=False` and `SECRET_KEY` is not set (enforced in production).
- `ALLOWED_HOSTS`: Splits comma-separated env var, strips whitespace, filters empty entries.

**Alternatives considered**:
- django-environ: Adds dependency for simple case; `os.environ.get()` is sufficient
- python-decouple: Similar to django-environ; overkill for this project

### 2. Application Server

**Decision**: Gunicorn with gthread worker class.

**Rationale**: Gunicorn is the standard Python WSGI server. The gthread worker uses greenlet threads, which is sufficient for Django's synchronous views and avoids the overhead of async worker setup. Render supports both gthread and uvicorn worker classes.

**Alternatives considered**:
- Gunicorn with Uvicorn worker: Adds async support for potential future WebSocket/SSE needs, but unnecessary complexity for current synchronous views
- Daphne: ASGI-only; Gunicorn is more flexible
- uWSGI: Heavier, more configuration needed

### 3. Static File Handling

**Decision**: WhiteNoise middleware for static file compression and caching.

**Rationale**: WhiteNoise serves static files directly from Django without needing nginx or CDN configuration. It compresses files and adds proper cache headers. Render's free tier doesn't include CDN.

**Alternatives considered**:
- Django's collectstatic + Render's static file serving: Less control over compression
- Whitenoise + CDN: More complex setup; not needed for current scale

### 4. Database Configuration

**Decision**: Use `dj-database-url` to parse DATABASE_URL environment variable.

**Rationale**: Standard library for parsing database URLs. Render provides DATABASE_URL for PostgreSQL. Falls back to SQLite for local development.

**Alternatives considered**:
- Manual URL parsing: More error-prone
- django-environ: Adds unnecessary dependency

### 5. Build Script

**Decision**: Create `build.sh` script for Render build process.

**Rationale**: Render executes a build script during deployment. This script installs dependencies, runs collectstatic, and applies migrations.

**Alternatives considered**:
- Inline commands in render.yaml: Less maintainable
- Dockerfile: More complex than needed for this project

## Risks / Trade-offs

**Risk**: Environment variable misconfiguration in production → Mitigation: Add deployment check tests and document required variables clearly

**Risk**: WhiteNoise performance under high load → Mitigation: Acceptable for current scale; can add CDN later if needed

**Risk**: SQLite fallback in development may mask PostgreSQL-specific issues → Mitigation: Document that production uses PostgreSQL; run tests with SQLite (acceptable for this app)

**Risk**: Gunicorn/gthread worker configuration may need tuning → Mitigation: Start with sensible defaults; document how to adjust workers

## Migration Plan

1. Update settings.py with environment variable support
2. Add gunicorn, whitenoise, dj-database-url to requirements
3. Create build.sh and render.yaml
4. Add production configuration tests
5. Run Django deployment checks
6. Update README.md with deployment instructions
7. Test locally with production settings
8. Deploy to Render

## Open Questions

- Should we add SSL/HTTPS configuration? (Render provides this by default)
- Do we need to configure CORS for API access? (Not currently needed)
- Should we add health check endpoint? (Render provides basic health checks)
