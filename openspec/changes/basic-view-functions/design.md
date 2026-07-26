## Context

The BlogSpace blog app has 7 Django view classes implemented in `blog/views.py` with corresponding URL patterns in `blog/urls.py`. The views follow the services/selectors pattern mandated by AGENTS.md, where write operations go through `services.py` and read operations go through `selectors.py`. The URL patterns use Django's namespace feature with `app_name = "blog"`.

This change documents the existing implementation without modifying any code.

## Goals / Non-Goals

**Goals:**
- Document each view class's purpose, type, template, auth requirements, and data flow
- Document URL patterns and naming conventions
- Document the services/selectors pattern and how views use it
- Create a reference for future contributors

**Non-Goals:**
- Adding new views or URLs
- Modifying existing implementation
- Creating API documentation (future change)
- Documenting template internals or CSS

## Decisions

**Decision 1: Single spec file for all views**
- Rationale: All views are part of one cohesive blog system. A single `view-functions/spec.md` keeps related documentation together and avoids fragmentation.
- Alternatives considered: Separate spec per view - rejected as overly granular for 7 related views.

**Decision 2: Document at implementation level**
- Rationale: The specs should document what exists (view classes, URL patterns) rather than abstract features. This matches the "view-functions" capability name.
- Alternatives considered: Feature-level documentation - rejected because existing specs already cover features (blog-posts, user-auth).

**Decision 3: Include services/selectors pattern**
- Rationale: The services/selectors separation is a key architectural pattern per AGENTS.md. Documenting how views use it provides complete context.
- Alternatives considered: Omitting data layer details - rejected because views depend on selectors/services.

## Risks / Trade-offs

- **Risk**: Documentation may become stale if views change → **Mitigation**: Specs focus on stable patterns (view types, URL structure) not implementation details
- **Risk**: Single spec file may become large → **Mitigation**: 7 views is manageable; can split later if needed
