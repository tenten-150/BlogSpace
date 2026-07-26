## Purpose

Semantic HTML structure, ARIA landmarks, focus management, and keyboard navigation for BlogSpace.

## Requirements

### Requirement: Page uses semantic HTML structure
The system SHALL use semantic HTML elements for page structure.

#### Scenario: Base template structure
- **WHEN** user views any page
- **THEN** page contains `<header>`, `<nav>`, `<main>`, and `<footer>` elements

#### Scenario: Post list uses article elements
- **WHEN** user views post list page
- **THEN** each post is wrapped in an `<article>` element

#### Scenario: Post detail uses article element
- **WHEN** user views post detail page
- **THEN** post content is wrapped in an `<article>` element

### Requirement: Navigation has ARIA landmarks
The system SHALL provide ARIA landmarks for navigation.

#### Scenario: Main navigation has aria-label
- **WHEN** user views any page
- **THEN** `<nav>` element has `aria-label="Main navigation"` attribute

#### Scenario: Skip-to-content link exists
- **WHEN** user loads any page
- **THEN** skip-to-content link is present as first focusable element

#### Scenario: Skip link targets main content
- **WHEN** user activates skip-to-content link
- **THEN** focus moves to `<main>` element

### Requirement: Focus indicators are visible
The system SHALL show visible focus indicators for keyboard navigation.

#### Scenario: Focus ring on interactive elements
- **WHEN** user navigates with keyboard (Tab key)
- **THEN** focused element shows visible focus ring (outline)

#### Scenario: Focus ring not shown for mouse clicks
- **WHEN** user clicks an element with mouse
- **THEN** focus ring is not displayed

### Requirement: Headings follow hierarchy
The system SHALL maintain proper heading hierarchy.

#### Scenario: Single h1 per page
- **WHEN** user views any page
- **THEN** page contains exactly one `<h1>` element

#### Scenario: Headings are not skipped
- **WHEN** user views any page
- **THEN** heading levels do not skip (e.g., h1 to h3 without h2)

### Requirement: Images have alt text
The system SHALL provide alt text for all images.

#### Scenario: Decorative images have empty alt
- **WHEN** page contains decorative images
- **THEN** images have `alt=""` attribute

#### Scenario: Informative images have descriptive alt
- **WHEN** page contains informative images
- **THEN** images have descriptive alt text
