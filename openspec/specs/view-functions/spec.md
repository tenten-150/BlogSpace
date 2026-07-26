# View Functions

## Purpose

Defines the Django views that handle HTTP requests for the blog application, including post listing, detail, creation, author-specific views, and user authentication.

## Requirements

### Requirement: Post list view exists
The system SHALL have a `PostListView` that displays all blog posts ordered by most recent first.

#### Scenario: Post list page loads
- **WHEN** a user visits the root URL `/`
- **THEN** the system displays `blog/post_list.html` with posts ordered by `created_at` descending

#### Scenario: Post list uses selector
- **WHEN** `PostListView` queries posts
- **THEN** it calls `selectors.get_posts()` which uses `select_related("author")`

#### Scenario: Post list supports search query
- **WHEN** a user visits `/?q=searchterm`
- **THEN** the system displays only posts whose titles contain the search term

#### Scenario: Post list returns HTML fragment for HTMX
- **WHEN** request includes `HX-Request` header
- **THEN** the system returns only the post list HTML fragment without full page wrapper

### Requirement: Post detail view exists
The system SHALL have a `PostDetailView` that displays a single blog post with all fields.

#### Scenario: Post detail page loads
- **WHEN** a user visits `/post/<int:pk>/`
- **THEN** the system displays `blog/post_detail.html` with the post's title, body, author, and timestamps

#### Scenario: Post detail uses selector
- **WHEN** `PostDetailView` queries a post
- **THEN** it calls `selectors.get_posts()` filtered by primary key

### Requirement: Post create view exists
The system SHALL have a `PostCreateView` that allows authenticated users to create new posts.

#### Scenario: Post create page requires authentication
- **WHEN** an unauthenticated user visits `/post/create/`
- **THEN** the system redirects to `/login/?next=/post/create/`

#### Scenario: Post create page loads for authenticated users
- **WHEN** an authenticated user visits `/post/create/`
- **THEN** the system displays `blog/post_create.html` with a `PostForm`

#### Scenario: Post create uses service
- **WHEN** an authenticated user submits valid post data
- **THEN** `PostCreateView` calls `services.create_post()` with title, body, and author

### Requirement: Author posts view exists
The system SHALL have an `AuthorPostListView` that displays posts by the current authenticated user.

#### Scenario: Author posts page requires authentication
- **WHEN** an unauthenticated user visits `/my-posts/`
- **THEN** the system redirects to `/login/?next=/my-posts/`

#### Scenario: Author posts page loads for authenticated users
- **WHEN** an authenticated user visits `/my-posts/`
- **THEN** the system displays `blog/author_posts.html` with only that user's posts

#### Scenario: Author posts uses selector
- **WHEN** `AuthorPostListView` queries posts
- **THEN** it calls `selectors.get_posts_by_author(author=request.user)`

### Requirement: Registration view exists
The system SHALL have a `RegistrationView` that allows new users to create accounts.

#### Scenario: Registration page loads
- **WHEN** a user visits `/register/`
- **THEN** the system displays `blog/registration.html` with a `RegistrationForm`

#### Scenario: Registration logs in user
- **WHEN** a user submits valid registration data
- **THEN** the system creates the user account and logs them in automatically

### Requirement: Login view exists
The system SHALL use Django's built-in `LoginView` for user authentication.

#### Scenario: Login page loads
- **WHEN** a user visits `/login/`
- **THEN** the system displays `blog/login.html` with username and password fields

#### Scenario: Login redirects to post list
- **WHEN** a user submits valid credentials
- **THEN** the system authenticates them and redirects to `/`

### Requirement: Logout view exists
The system SHALL use Django's built-in `LogoutView` for ending user sessions.

#### Scenario: Logout redirects to login
- **WHEN** an authenticated user visits `/logout/`
- **THEN** the system ends their session and redirects to `/`

### Requirement: URL namespace defined
The blog app SHALL define `app_name = "blog"` for URL namespacing.

#### Scenario: URLs are namespaced
- **WHEN** templates reference blog URLs
- **THEN** they use the format `{% url 'blog:<url_name>' %}`

### Requirement: Services/selectors pattern used
Views SHALL separate write operations (services) from read operations (selectors).

#### Scenario: Write operations use services
- **WHEN** a view creates, updates, or deletes data
- **THEN** it calls the corresponding function in `blog/services.py`

#### Scenario: Read operations use selectors
- **WHEN** a view queries data
- **THEN** it calls the corresponding function in `blog/selectors.py`
