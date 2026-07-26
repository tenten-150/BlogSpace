## Why

The BlogSpace blog app has working view functions and URL mappings, but no formal documentation in the OpenSpec system. The existing specs cover features (blog-posts, user-auth) but not the implementation layer. Documenting the view functions and URL patterns helps future contributors understand the architecture and maintains consistency with the spec-driven workflow.

## What Changes

- Create `specs/view-functions/spec.md` documenting all 7 Django views and their URL mappings
- Document the services/selectors pattern used for data access
- Document URL namespace conventions and authentication patterns
- No code changes, no new features, no breaking changes

## Capabilities

### New Capabilities

- `view-functions`: Documentation of Django view classes, URL patterns, template mappings, and data flow patterns used in the blog app

### Modified Capabilities

<!-- No existing specs are being modified -->

## Impact

- Documentation files only: `openspec/changes/basic-view-functions/specs/view-functions/spec.md`
- No code, API, dependency, or system changes
