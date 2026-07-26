## Context

BlogSpace is a Django blog application with 7 templates, 1 CSS file, and Bootstrap 5.3. The current UI has:
- Inline styles in `base.html` (`<style>` block)
- Basic Bootstrap classes without semantic HTML
- No ARIA attributes or focus indicators
- No responsive navigation (navbar doesn't collapse on mobile)
- No skip-to-content link for keyboard users
- Form error messages not announced to screen readers

## Goals / Non-Goals

**Goals:**
- Add semantic HTML structure (header, nav, main, footer, article, section)
- Move inline styles to external CSS
- Add responsive design (mobile-first approach)
- Add accessibility features (ARIA landmarks, focus indicators, skip link)
- Improve form accessibility (error announcements, proper labels)
- Add tests for accessibility compliance

**Non-Goals:**
- Redesigning the visual appearance (keeping Bootstrap look)
- Adding new pages or features
- Changing URL structure
- Modifying backend logic

## Decisions

**Decision 1: Keep Bootstrap, enhance with custom CSS**
- Rationale: Bootstrap provides responsive grid and components. We enhance with semantic HTML and accessibility without replacing the framework.
- Alternatives considered: Replace with Tailwind/rebuild from scratch - rejected as too much work for this scope.

**Decision 2: Use `role` attributes sparingly**
- Rationale: Modern HTML5 semantic elements (`<nav>`, `<main>`, `<article>`) provide implicit ARIA roles. Only add explicit `role` where HTML semantics are insufficient.
- Alternatives considered: Add `role` to every element - rejected as redundant and maintenance burden.

**Decision 3: Focus indicators via CSS `:focus-visible`**
- Rationale: Shows focus ring only for keyboard users, not mouse clicks. Better UX than `:focus` which shows for all interactions.
- Alternatives considered: Always show focus ring - rejected as visually noisy for mouse users.

**Decision 4: Add accessibility tests using Django's test client**
- Rationale: Can verify HTML structure (heading hierarchy, form labels, ARIA attributes) without browser automation.
- Alternatives considered: Use Selenium/Playwright - rejected as heavy dependency for basic checks.

## Risks / Trade-offs

- **Risk**: Breaking existing layout → **Mitigation**: Test on multiple screen sizes, keep Bootstrap grid intact
- **Risk**: Accessibility tests may be brittle → **Mitigation**: Test structural elements, not exact markup
- **Risk**: Performance impact from additional CSS → **Mitigation**: Minimal, CSS is small and cached
