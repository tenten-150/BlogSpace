## Why

Users currently must submit a full page reload to search blog posts. This creates friction and slow feedback loops. HTMX enables instant search results with minimal JavaScript, improving the user experience while keeping the server-side rendering approach.

## What Changes

- Install and configure `django-htmx` middleware
- Add HTMX script to static files
- Add search input to post list page with debounced HTMX requests
- Create server endpoint returning HTML fragment of matching posts
- Preserve normal GET search fallback for no-JS users
- Add selectors for search query filtering
- Update views to handle HTMX partial responses
- Add tests for search functionality

## Capabilities

### New Capabilities

- `post-search`: Real-time blog post search with HTMX, including debounced input, partial HTML responses, and fallback behavior

### Modified Capabilities

- `view-functions`: Add search query parameter handling to post list view
- `ui-accessibility`: Ensure search input has proper ARIA attributes

## Impact

- `blog/selectors.py` - Add search filter logic
- `blog/views.py` - Add HTMX detection and partial response handling
- `blog/urls.py` - Add search endpoint
- `blog/templates/blog/post_list.html` - Add search input and HTMX attributes
- `blog/templates/blog/base.html` - Add HTMX script
- `blog/static/htmx/` - Add HTMX library files
- `config/settings.py` - Add `django_htmx` to INSTALLED_APPS, add middleware
- `blog/tests.py` - Add search tests
- `requirements.txt` - Add `django-htmx` dependency
