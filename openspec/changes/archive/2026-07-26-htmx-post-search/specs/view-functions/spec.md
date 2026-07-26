## MODIFIED Requirements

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
