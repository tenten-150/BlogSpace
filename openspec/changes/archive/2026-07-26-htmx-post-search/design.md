## Context

BlogSpace is a Django blog application with server-rendered templates. The post list page currently requires a full page reload to filter posts. The application uses Bootstrap 5.3 for styling and has a selector-based architecture for read queries.

## Goals / Non-Goals

**Goals:**
- Add real-time search with debounced HTMX requests
- Return HTML fragments for partial page updates
- Preserve normal GET fallback for no-JS users
- Keep server-side rendering approach (no JavaScript frameworks)
- Maintain existing selector architecture for query logic

**Non-Goals:**
- Full-text search with Elasticsearch/similar
- Search across multiple content types
- Advanced search filters (date range, author, etc.)
- Client-side search indexing

## Decisions

**Decision 1: Use django-htmx middleware**
- Rationale: Provides HTMX integration with Django's request/response cycle. Handles HTMX-specific headers and partial rendering.
- Alternatives considered: Raw HTMX.js without middleware - rejected as more boilerplate needed.

**Decision 2: Server returns HTML fragments**
- Rationale: HTMX expects HTML responses. Template fragments with `{% include %}` or separate partial templates keep code DRY.
- Alternatives considered: JSON API + client-side rendering - rejected as breaks server-rendered approach.

**Decision 3: Debounce on client side**
- Rationale: HTMX supports `hx-trigger="keyup changed delay:500ms"` natively. No custom JavaScript needed.
- Alternatives considered: Server-side rate limiting - rejected as adds complexity without benefit.

**Decision 4: Preserve GET fallback**
- Rationale: Accessibility and progressive enhancement. Users without JavaScript still get working search.
- Alternatives considered: HTMX-only - rejected as breaks no-JS experience.

**Decision 5: Search in selectors.py**
- Rationale: Follows existing architecture. Search is a read/query operation belonging in selectors.
- Alternatives considered: View-level filtering - rejected as breaks convention.

## Risks / Trade-offs

- **Risk**: HTMX script size (~14KB gzipped) → **Mitigation**: Cache aggressively, serve from CDN as fallback
- **Risk**: Search queries on every keystroke → **Mitigation**: Debounce delay reduces requests
- **Risk**: Partial HTML fragments may drift from full templates → **Mitigation**: Use template inheritance for fragments
