## ADDED Requirements

### Requirement: Search input displays on post list page
The system SHALL display a search input field on the post list page.

#### Scenario: Search input is visible
- **WHEN** user views the post list page
- **THEN** a search input field is visible above the post list

#### Scenario: Search input has placeholder text
- **WHEN** user views the search input
- **THEN** input displays placeholder text "Search posts..."

### Requirement: HTMX search triggers on input
The system SHALL send HTMX requests when user types in search input.

#### Scenario: HTMX request on keyup
- **WHEN** user types in search input
- **THEN** system sends GET request to search endpoint after 500ms delay

#### Scenario: HTMX updates post list
- **WHEN** search request completes
- **THEN** system replaces post list section with response HTML

### Requirement: Server returns HTML fragment
The system SHALL return HTML fragments for search requests.

#### Scenario: Matching posts returned
- **WHEN** search query matches post titles
- **THEN** system returns HTML fragment containing matching posts

#### Scenario: No matches returned
- **WHEN** search query matches no posts
- **THEN** system returns HTML fragment with "No posts found" message

#### Scenario: Empty query returns all posts
- **WHEN** search query is empty
- **THEN** system returns all posts

### Requirement: GET fallback for no-JS users
The system SHALL support normal GET search without JavaScript.

#### Scenario: GET parameter search
- **WHEN** user submits search form without JavaScript
- **THEN** system filters posts by query parameter

#### Scenario: Search results persist on page load
- **WHEN** user loads page with search query parameter
- **THEN** system displays filtered results
