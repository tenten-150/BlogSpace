## Why

BlogSpace is currently configured for local development only. To deploy to production on Render, we need proper configuration for security (environment variables), performance (Gunicorn with gthread worker), static file serving (WhiteNoise), and database (PostgreSQL). Without these changes, the application cannot be safely or reliably deployed.

## What Changes

- Move SECRET_KEY, DEBUG, ALLOWED_HOSTS, and DATABASE_URL from hardcoded values to environment variables
- Add Gunicorn with gthread worker as the production application server
- Add WhiteNoise for static file compression and caching
- Configure WhiteNoise middleware for collectstatic integration
- Add build script (`build.sh`) and Render deployment configuration (`render.yaml`)
- Document that media storage is not required (no user uploads) and recommend external object storage if uploads are added later
- Add production configuration tests
- Run Django deployment checks
- Update README.md with local production and Render deployment instructions

## Capabilities

### New Capabilities

- `deployment`: Production deployment configuration including environment variables, WSGI/ASGI server, static file handling, Render configuration, and deployment documentation

### Modified Capabilities

- `view-functions`: Minor modification to support production settings (if needed for deployment checks)

## Impact

- **Settings**: `config/settings.py` will read environment variables instead of hardcoded values
- **Dependencies**: New packages added: `gunicorn`, `whitenoise`
- **Build**: New files: `build.sh`, `render.yaml`
- **Static Files**: WhiteNoise will serve static files in production
- **Documentation**: README.md updated with deployment instructions
- **Tests**: New tests for production configuration validation
