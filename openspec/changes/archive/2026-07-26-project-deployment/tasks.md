## 1. Dependencies

- [x] 1.1 Add gunicorn to requirements
- [x] 1.2 Add whitenoise to requirements
- [x] 1.3 Add dj-database-url to requirements

## 2. Settings Configuration

- [x] 2.1 Update settings.py to read SECRET_KEY from environment variable
- [x] 2.2 Update settings.py to read DEBUG from environment variable (default False)
- [x] 2.3 Update settings.py to read ALLOWED_HOSTS from environment variable
- [x] 2.4 Update settings.py to read DATABASE_URL from environment variable
- [x] 2.5 Add dj-database-url import and database configuration
- [x] 2.6 Add WhiteNoise middleware to MIDDLEWARE
- [x] 2.7 Configure WhiteNoise static file settings

## 3. Build Configuration

- [x] 3.1 Create build.sh script for Render deployment
- [x] 3.2 Create render.yaml configuration file

## 4. Documentation

- [x] 4.1 Add media storage documentation to settings.py
- [x] 4.2 Update README.md with local production testing instructions
- [x] 4.3 Update README.md with Render deployment instructions

## 5. Testing

- [x] 5.1 Add production configuration tests
- [x] 5.2 Run Django deployment checks
- [x] 5.3 Verify all existing tests still pass

## 6. Verification

- [x] 6.1 Test locally with production settings
- [x] 6.2 Verify collectstatic works correctly
- [x] 6.3 Verify WhiteNoise serves static files

## 7. Code Review Fixes

- [x] 7.1 Raise ImproperlyConfigured when SECRET_KEY missing in production
- [x] 7.2 Use CompressedManifestStaticFilesStorage with test override
- [x] 7.3 Rewrite ProductionConfigTest to test behavior, not just existence
- [x] 7.4 Pin dependency upper bounds in requirements.txt
- [x] 7.5 Fix broken markdown and formatting in README.md
- [x] 7.6 Add defensive ALLOWED_HOSTS parsing with strip/filter
- [x] 7.7 Update design doc to reflect gthread worker class
- [x] 7.8 Update spec and proposal to reference gthread worker