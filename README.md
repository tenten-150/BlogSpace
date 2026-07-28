# BlogSpace

## Project Outline

BlogSpace is a web application where users can read and share blog posts. Registered users can log in and create their own blog posts.

## Development Environment

* Python 3.14
* Virtual Environment (uv)
* Git / GitHub

## Tools Used

* Django
* Black (formatter)
* Ruff (linter)
* Coverage (test coverage)

## Local Development

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/BlogSpace.git
   cd BlogSpace
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:

   ```bash
   python manage.py migrate
   ```

5. Run the development server:

   ```bash
   python manage.py runserver
   ```

6. Visit http://127.0.0.1:8000/ in your browser.

## Local Production Testing

To test with production settings locally:

1. Set environment variables:

   ```bash
   # Windows (PowerShell)
   $env:SECRET_KEY="your-secret-key-here"
   $env:DEBUG="False"
   $env:ALLOWED_HOSTS="127.0.0.1,localhost"

   # macOS/Linux
   export SECRET_KEY="your-secret-key-here"
   export DEBUG="False"
   export ALLOWED_HOSTS="127.0.0.1,localhost"
   ```

2. Collect static files:

   ```bash
   python manage.py collectstatic --no-input
   ```

3. Run with Gunicorn:

   ```bash
   gunicorn config.wsgi:application --bind 127.0.0.1:8000 --workers 2
   ```

4. Visit http://127.0.0.1:8000/ in your browser.

## Render Deployment

BlogSpace is configured for deployment on Render.

### Prerequisites

* A Render account (https://render.com)
* Your code pushed to a Git repository (GitHub, GitLab, or Bitbucket)

### Deployment Steps

1. Log in to Render and click "New+" → "Web Service"
2. Connect your Git repository
3. Render will detect the `render.yaml` configuration automatically
4. Configure the service:
   * **Name**: blogspace
   * **Runtime**: Python
   * **Build Command**: `./build.sh`
   * **Start Command**: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --worker-class gthread`
5. Add environment variables:
   * `SECRET_KEY`: Generate a secure random key (Render can generate this automatically)
   * `DEBUG`: `false`
   * `ALLOWED_HOSTS`: `.onrender.com`
   * `DATABASE_URL`: Will be automatically linked from the PostgreSQL database
6. Create a PostgreSQL database:
   * In the Render dashboard, click "New+" → "PostgreSQL"
   * Name it `blogspace-db`
   * The `DATABASE_URL` will be automatically linked to your web service
7. Deploy the service
8. Visit your deployed application:
https://blogspace-8f19.onrender.com/

### Configuration Notes

* **Database**: Render PostgreSQL is used in production. SQLite is used for local development.
* **Static Files**: WhiteNoise serves static files with compression and caching.
* **Media Files**: No media storage is required as there are no user-uploaded files. If media uploads are added in the future, use external object storage (e.g., AWS S3, Cloudflare R2, or Render's object storage).
* **Environment Variables**: Sensitive configuration is read from environment variables:
  * `SECRET_KEY`: Django secret key (required in production)
  * `DEBUG`: Debug mode (default: False)
  * `ALLOWED_HOSTS`: Comma-separated list of allowed hostnames
  * `DATABASE_URL`: PostgreSQL connection URL

## Testing

Run the test suite:

```bash
python manage.py test
```

Run deployment checks:

```bash
python manage.py check --deploy
```
