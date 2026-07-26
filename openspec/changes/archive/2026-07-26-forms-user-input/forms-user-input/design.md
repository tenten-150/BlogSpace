## Context

The blog app has 3 forms handling user input:
- `PostForm` (ModelForm) - Creates blog posts
- `RegistrationForm` (UserCreationForm) - Registers new users
- Login (Django built-in) - Authenticates users

All forms use POST method with CSRF protection. Validation happens at form level (Django forms) and model level (`full_clean()` in services).

## Goals / Non-Goals

**Goals:**
- Document each form's fields, validation rules, HTTP method, and post-submission behavior
- Add missing validation (title minimum length)
- Create testable specs for form validation

**Non-Goals:**
- Adding new forms (e.g., edit form, profile form)
- Changing existing form behavior
- Adding client-side validation
- Documenting template rendering details

## Decisions

**Decision 1: Single spec file for all forms**
- Rationale: All forms are part of one cohesive input handling system. A single `forms-validation/spec.md` keeps related documentation together.
- Alternatives considered: Separate spec per form - rejected as overly granular for 3 related forms.

**Decision 2: Document at form level**
- Rationale: Specs should document what exists (fields, validation, method) rather than abstract features. This matches the "forms-validation" capability name.
- Alternatives considered: Feature-level documentation - rejected because existing specs already cover features (blog-posts, user-auth).

**Decision 3: Add title minimum length validation**
- Rationale: PostForm currently has no explicit title length validation beyond the model's max_length=200. Adding a minimum length of 1 character ensures non-empty titles.
- Alternatives considered: Adding more complex validation - rejected as unnecessary for basic blog.

## Risks / Trade-offs

- **Risk**: Adding validation may break existing tests → **Mitigation**: Tests use valid data, so new validation won't affect them
- **Risk**: Documentation may become stale if forms change → **Mitigation**: Specs focus on stable patterns (fields, method) not implementation details
