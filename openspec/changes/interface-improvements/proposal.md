## Why

The BlogSpace UI uses basic Bootstrap with inline styles, lacks semantic HTML, has no focus indicators for keyboard navigation, and doesn't follow accessibility best practices (ARIA labels, proper heading hierarchy, form error announcements). This limits usability for keyboard users, screen reader users, and mobile devices.

## What Changes

- Add semantic HTML elements (`<header>`, `<nav>`, `<main>`, `<footer>`, `<article>`, `<section>`)
- Move inline styles to external CSS file
- Add responsive design improvements (mobile-friendly navigation, flexible layouts)
- Add accessibility features (ARIA labels, focus indicators, error announcements, proper heading hierarchy)
- Improve form labels, buttons, and error messages
- Add skip-to-content link for keyboard users
- Add tests for accessibility (heading structure, form labels, ARIA attributes)

## Capabilities

### New Capabilities

- `ui-accessibility`: Semantic HTML, ARIA attributes, focus management, keyboard navigation
- `ui-responsive`: Mobile-first responsive design, flexible layouts, breakpoint handling

### Modified Capabilities

- `forms-validation`: Add ARIA attributes to form error messages, improve error announcement for screen readers

## Impact

- `blog/templates/blog/base.html` - Semantic structure, skip link, ARIA landmarks
- `blog/templates/blog/post_list.html` - Semantic article elements, improved headings
- `blog/templates/blog/post_detail.html` - Semantic article element
- `blog/templates/blog/post_create.html` - Form accessibility improvements
- `blog/templates/blog/login.html` - Form accessibility improvements
- `blog/templates/blog/registration.html` - Form accessibility improvements
- `blog/templates/blog/author_posts.html` - Semantic improvements
- `blog/static/blog/style.css` - Responsive styles, focus indicators, mobile improvements
- `blog/tests.py` - Add accessibility tests
