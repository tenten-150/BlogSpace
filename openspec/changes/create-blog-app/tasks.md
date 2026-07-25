## 1. App Setup

- [x] 1.1 Create `blog` Django app using `python manage.py startapp blog`
- [x] 1.2 Add `blog` to `INSTALLED_APPS` in `config/settings.py`

## 2. Models

- [x] 2.1 Create `Post` model with title, body, author (FK to User), created_at, updated_at
- [x] 2.2 Add `__str__` method to Post model returning title
- [x] 2.3 Add `get_absolute_url` method to Post model
- [x] 2.4 Run `makemigrations` and `migrate`

## 3. Services & Selectors

- [x] 3.1 Create `blog/services.py` with `create_post` function
- [x] 3.2 Create `blog/selectors.py` with `get_posts`, `get_post`, `get_posts_by_author` functions

## 4. Views & URLs

- [x] 4.1 Create post list view and template
- [x] 4.2 Create post detail view and template
- [x] 4.3 Create post create view and template (login required)
- [x] 4.4 Create author posts view and template
- [x] 4.5 Create `blog/urls.py` and wire into `config/urls.py`

## 5. User Authentication

- [x] 5.1 Create registration view and template
- [x] 5.2 Create login view and template
- [x] 5.3 Create logout view and redirect
- [x] 5.4 Add authentication URLs to `blog/urls.py`

## 6. Admin

- [x] 6.1 Register Post model in `blog/admin.py`
- [x] 6.2 Add list display and search fields for Post admin

## 7. Templates & Static

- [x] 7.1 Create base template with navigation
- [x] 7.2 Create `blog/templates/blog/` directory structure
- [x] 7.3 Add basic CSS in `blog/static/blog/`

## 8. Testing

- [x] 8.1 Create `blog/tests.py` with tests for user login
- [x] 8.2 Add tests for blog post creation
