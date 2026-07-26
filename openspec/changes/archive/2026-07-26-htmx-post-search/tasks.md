## 1. Setup

- [x] 1.1 Install django-htmx package
- [x] 1.2 Add django_htmx to INSTALLED_APPS in settings.py
- [x] 1.3 Add HtmxMiddleware to MIDDLEWARE in settings.py
- [x] 1.4 Download HTMX script to static/htmx/htmx.min.js
- [x] 1.5 Add HTMX script tag to base.html

## 2. Selectors

- [x] 2.1 Add search_posts() function to selectors.py
- [x] 2.2 Implement title__icontains filter for search query

## 3. Views

- [x] 3.1 Update PostListView to accept query parameter 'q'
- [x] 3.2 Add HTMX detection using request.headers.get('HX-Request')
- [x] 3.3 Return partial template for HTMX responses
- [x] 3.4 Return full page for normal requests

## 4. Templates

- [x] 4.1 Create post_list_fragment.html for HTMX responses
- [x] 4.2 Add search input to post_list.html with hx-get attribute
- [x] 4.3 Add hx-trigger="keyup changed delay:500ms" to search input
- [x] 4.4 Add hx-target="#post-list" to search input
- [x] 4.5 Add aria-live="polite" to results container
- [x] 4.6 Add aria-label to search input

## 5. URLs

- [x] 5.1 Add search endpoint to urls.py (optional, can use existing list URL)

## 6. Testing

- [x] 6.1 Add test for search returns matching posts
- [x] 6.2 Add test for search returns no results message
- [x] 6.3 Add test for empty query returns all posts
- [x] 6.4 Add test for HTMX request returns partial template
- [x] 6.5 Add test for normal request returns full page
- [x] 6.6 Add test for search input has aria-label
- [x] 6.7 Run all tests to ensure no regressions
