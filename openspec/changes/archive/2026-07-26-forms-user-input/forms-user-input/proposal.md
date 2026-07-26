## Why

The blog app has working forms (PostForm, RegistrationForm, Login) but no formal documentation of validation rules, HTTP methods, or post-submission behavior. The existing specs cover features (blog-posts, user-auth) but not the form validation layer. Documenting forms helps future contributors understand input handling and ensures consistent validation.

## What Changes

- Create `specs/forms-validation/spec.md` documenting all 3 forms
- Document validation rules, HTTP methods, and post-submission behavior
- Add title minimum length validation to PostForm
- No new forms, no breaking changes

## Capabilities

### New Capabilities

- `forms-validation`: Documentation of form fields, validation rules, HTTP methods, and submission behavior for PostForm, RegistrationForm, and Login

### Modified Capabilities

<!-- No existing specs are being modified -->

## Impact

- Documentation files only: `openspec/changes/forms-user-input/specs/forms-validation/spec.md`
- Minor code change: `blog/forms.py` (add title validation)
- No API, dependency, or system changes
