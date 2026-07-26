## ADDED Requirements

### Requirement: Search input has accessible label
The system SHALL provide accessible labels for search input.

#### Scenario: Search input has visible label
- **WHEN** user views the search input
- **THEN** input has a visible label "Search posts"

#### Scenario: Search input has aria-label
- **WHEN** user views the search input
- **THEN** input has `aria-label="Search blog posts"` attribute

### Requirement: Search results announced to screen readers
The system SHALL announce search results to screen readers.

#### Scenario: Results count announced
- **WHEN** search results are displayed
- **THEN** screen reader announces "X posts found" or "No posts found"

#### Scenario: Live region for results
- **WHEN** search input is present
- **THEN** results container has `aria-live="polite"` attribute
