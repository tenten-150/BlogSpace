## ADDED Requirements

### Requirement: Post model exists
The system SHALL have a `Post` model with fields: `title` (CharField, max_length=200), `body` (TextField), `author` (ForeignKey to User), `created_at` (DateTimeField, auto_now_add=True), `updated_at` (DateTimeField, auto_now=True).

#### Scenario: Post can be created
- **WHEN** a user provides title, body, and is authenticated
- **THEN** a Post record is created with the user as author and timestamps set

#### Scenario: Post has required fields
- **WHEN** a Post is created
- **THEN** it has title, body, author, created_at, and updated_at fields

### Requirement: User can create a post
The system SHALL allow authenticated users to create blog posts via a form.

#### Scenario: Authenticated user creates post
- **WHEN** an authenticated user submits the post creation form with valid data
- **THEN** a new Post is created with the user as author

#### Scenario: Unauthenticated user cannot create post
- **WHEN** an unauthenticated user attempts to access the post creation page
- **THEN** they are redirected to the login page

### Requirement: User can view post list
The system SHALL display a list of all blog posts, ordered by most recent first.

#### Scenario: Post list page displays posts
- **WHEN** a user visits the post list page
- **THEN** they see all posts ordered by created_at descending

#### Scenario: Post list shows author and timestamp
- **WHEN** posts are displayed in the list
- **THEN** each post shows its author username and creation timestamp

### Requirement: User can view post detail
The system SHALL display individual post details including title, body, author, and timestamps.

#### Scenario: Post detail page shows full post
- **WHEN** a user visits a post detail page
- **THEN** they see the full title, body, author, created_at, and updated_at

### Requirement: Author can view their posts
The system SHALL allow users to view posts filtered by a specific author.

#### Scenario: View posts by author
- **WHEN** a user visits the author's posts page
- **THEN** they see only posts by that author, ordered by most recent first

### Requirement: Post has string representation
The system SHALL display a human-readable string for Post objects.

#### Scenario: Post string representation
- **WHEN** a Post object is converted to string
- **THEN** it displays the post title

### Requirement: Post admin registration
The system SHALL register the Post model in Django admin for staff management.

#### Scenario: Admin can manage posts
- **WHEN** a staff user accesses the Django admin
- **THEN** they can view, create, edit, and delete Post records
