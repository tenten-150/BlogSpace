import os
from unittest import mock

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Post

User = get_user_model()

SIMPLE_STATICFILES_STORAGE = (
    "django.contrib.staticfiles.storage.StaticFilesStorage"
)


class _NoManifestStorageMixin:
    """Use StaticFilesStorage in tests to avoid needing a collectstatic manifest."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        from django.test.utils import override_settings as _override

        cls._storage_override = _override(
            STORAGES={"staticfiles": {"BACKEND": SIMPLE_STATICFILES_STORAGE}}
        )
        cls._storage_override.enable()

    @classmethod
    def tearDownClass(cls):
        cls._storage_override.disable()
        super().tearDownClass()


class UserLoginTest(_NoManifestStorageMixin, TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
            email="test@example.com",
        )

    def test_login_page_loads(self):
        response = self.client.get(reverse("blog:login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Login")

    def test_successful_login(self):
        response = self.client.post(
            reverse("blog:login"),
            {"username": "testuser", "password": "testpass123"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("blog:post_list"))

    def test_invalid_login(self):
        response = self.client.post(
            reverse("blog:login"),
            {"username": "testuser", "password": "wrongpassword"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Login")

    def test_logout(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(reverse("blog:logout"))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("blog:post_list"))


class UserRegistrationTest(_NoManifestStorageMixin, TestCase):
    def test_registration_page_loads(self):
        response = self.client.get(reverse("blog:register"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Register")

    def test_successful_registration(self):
        response = self.client.post(
            reverse("blog:register"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "testpass123!",
                "password2": "testpass123!",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(User.objects.count(), 1)
        user = User.objects.first()
        self.assertEqual(user.username, "newuser")
        self.assertEqual(user.email, "new@example.com")

    def test_registration_password_mismatch(self):
        response = self.client.post(
            reverse("blog:register"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "testpass123!",
                "password2": "differentpass",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "password fields didn")

    def test_registration_duplicate_username(self):
        User.objects.create_user(
            username="existinguser",
            password="testpass123",
            email="existing@example.com",
        )
        response = self.client.post(
            reverse("blog:register"),
            {
                "username": "existinguser",
                "email": "new@example.com",
                "password1": "testpass123!",
                "password2": "testpass123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")


class BlogPostCreationTest(_NoManifestStorageMixin, TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
            email="test@example.com",
        )

    def test_create_post_page_requires_login(self):
        response = self.client.get(reverse("blog:post_create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_create_post_page_loads_for_authenticated_user(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("blog:post_create"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create New Post")

    def test_successful_post_creation(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(
            reverse("blog:post_create"),
            {"title": "Test Post", "body": "This is a test post body."},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.count(), 1)
        post = Post.objects.first()
        self.assertEqual(post.title, "Test Post")
        self.assertEqual(post.body, "This is a test post body.")
        self.assertEqual(post.author, self.user)

    def test_post_validation_empty_title(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(
            reverse("blog:post_create"),
            {"title": "", "body": "This is a test post body."},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")

    def test_post_validation_whitespace_title_stripped(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(
            reverse("blog:post_create"),
            {"title": "   ", "body": "This is a test post body."},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")

    def test_post_validation_title_too_long(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(
            reverse("blog:post_create"),
            {"title": "x" * 201, "body": "This is a test post body."},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ensure this value has at most 200 characters")

    def test_post_list_shows_posts(self):
        Post.objects.create(
            title="Test Post",
            body="This is a test post body.",
            author=self.user,
        )
        response = self.client.get(reverse("blog:post_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Post")

    def test_post_detail_view(self):
        post = Post.objects.create(
            title="Test Post",
            body="This is a test post body.",
            author=self.user,
        )
        response = self.client.get(reverse("blog:post_detail", kwargs={"pk": post.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Post")
        self.assertContains(response, "This is a test post body.")


class AccessibilityTest(_NoManifestStorageMixin, TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
            email="test@example.com",
        )
        self.post = Post.objects.create(
            title="Test Post",
            body="This is a test post body.",
            author=self.user,
        )

    def test_base_template_has_semantic_html(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, "<nav")
        self.assertContains(response, "</nav>")
        self.assertContains(response, "<main")
        self.assertContains(response, "</main>")
        self.assertContains(response, "<footer>")
        self.assertContains(response, "</footer>")

    def test_nav_has_aria_label(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, 'aria-label="Main navigation"')

    def test_skip_to_content_link_exists(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, 'href="#main-content"')
        self.assertContains(response, "Skip to main content")

    def test_main_has_id(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, 'id="main-content"')

    def test_post_list_uses_article_elements(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, "<article")
        self.assertContains(response, "</article>")

    def test_post_detail_uses_article_element(self):
        response = self.client.get(reverse("blog:post_detail", kwargs={"pk": self.post.pk}))
        self.assertContains(response, "<article>")
        self.assertContains(response, "</article>")

    def test_heading_hierarchy(self):
        response = self.client.get(reverse("blog:post_list"))
        content = response.content.decode()
        h1_count = content.count("<h1")
        self.assertLessEqual(h1_count, 2)

    def test_form_error_has_role_alert(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(
            reverse("blog:post_create"),
            {"title": "", "body": "This is a test post body."},
        )
        self.assertContains(response, 'role="alert"')

    def test_form_error_has_aria_describedby(self):
        response = self.client.post(
            reverse("blog:register"),
            {
                "username": "",
                "email": "test@example.com",
                "password1": "testpass123!",
                "password2": "testpass123!",
            },
        )
        self.assertContains(response, "aria-describedby")


class PostSearchTest(_NoManifestStorageMixin, TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
            email="test@example.com",
        )
        self.post1 = Post.objects.create(
            title="Django Tutorial",
            body="Learn Django step by step.",
            author=self.user,
        )
        self.post2 = Post.objects.create(
            title="Python Tips",
            body="Useful Python programming tips.",
            author=self.user,
        )
        self.post3 = Post.objects.create(
            title="Web Development",
            body="Modern web development practices.",
            author=self.user,
        )

    def test_search_returns_matching_posts(self):
        response = self.client.get(reverse("blog:post_list"), {"q": "Django"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Tutorial")
        self.assertNotContains(response, "Python Tips")
        self.assertNotContains(response, "Web Development")

    def test_search_returns_no_results_message(self):
        response = self.client.get(reverse("blog:post_list"), {"q": "nonexistent"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No posts yet.")

    def test_empty_query_returns_all_posts(self):
        response = self.client.get(reverse("blog:post_list"), {"q": ""})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Tutorial")
        self.assertContains(response, "Python Tips")
        self.assertContains(response, "Web Development")

    def test_htmx_request_returns_partial_template(self):
        response = self.client.get(
            reverse("blog:post_list"),
            {"q": "Django"},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Tutorial")
        self.assertNotContains(response, "<!DOCTYPE html>")

    def test_normal_request_returns_full_page(self):
        response = self.client.get(reverse("blog:post_list"), {"q": "Django"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "<!DOCTYPE html>")

    def test_search_input_has_aria_label(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, 'aria-label="Search posts"')

    def test_search_case_insensitive(self):
        response = self.client.get(reverse("blog:post_list"), {"q": "django"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Tutorial")


class ProductionConfigTest(TestCase):
    def test_secret_key_from_environment(self):
        with mock.patch.dict(os.environ, {"SECRET_KEY": "test-key-12345"}):
            from importlib import reload
            import config.settings as settings_mod

            reload(settings_mod)
            self.assertEqual(settings_mod.SECRET_KEY, "test-key-12345")

    def test_secret_key_insecure_fallback_when_debug(self):
        env = {k: v for k, v in os.environ.items() if k != "SECRET_KEY"}
        with mock.patch.dict(os.environ, env, clear=True):
            from importlib import reload
            import config.settings as settings_mod

            reload(settings_mod)
            self.assertTrue(settings_mod.SECRET_KEY.startswith("django-insecure-"))

    def test_secret_key_missing_raises_in_production(self):
        env = {k: v for k, v in os.environ.items() if k not in ("SECRET_KEY", "DEBUG")}
        env["DEBUG"] = "False"
        with mock.patch.dict(os.environ, env, clear=True):
            from django.core.exceptions import ImproperlyConfigured
            from importlib import reload
            import config.settings as settings_mod

            with self.assertRaises(ImproperlyConfigured):
                reload(settings_mod)

    def test_debug_env_parsing(self):
        for value in ("true", "True", "1", "yes"):
            with mock.patch.dict(os.environ, {"DEBUG": value}):
                from importlib import reload
                import config.settings as settings_mod

                reload(settings_mod)
                self.assertTrue(settings_mod.DEBUG, f"DEBUG should be True for {value!r}")

        for value in ("false", "False", "0", "no", ""):
            env = {k: v for k, v in os.environ.items() if k not in ("DEBUG", "SECRET_KEY")}
            env["DEBUG"] = value
            env["SECRET_KEY"] = "test-key-for-debug-false"
            with mock.patch.dict(os.environ, env, clear=True):
                from importlib import reload
                import config.settings as settings_mod

                reload(settings_mod)
                self.assertFalse(settings_mod.DEBUG, f"DEBUG should be False for {value!r}")

    def test_allowed_hosts_comma_separated(self):
        env = {k: v for k, v in os.environ.items() if k != "ALLOWED_HOSTS"}
        env["ALLOWED_HOSTS"] = "example.com, *.onrender.com"
        with mock.patch.dict(os.environ, env, clear=True):
            from importlib import reload
            import config.settings as settings_mod

            reload(settings_mod)
            self.assertEqual(settings_mod.ALLOWED_HOSTS, ["example.com", "*.onrender.com"])

    def test_allowed_hosts_strips_whitespace(self):
        env = {k: v for k, v in os.environ.items() if k != "ALLOWED_HOSTS"}
        env["ALLOWED_HOSTS"] = " , , example.com , "
        with mock.patch.dict(os.environ, env, clear=True):
            from importlib import reload
            import config.settings as settings_mod

            reload(settings_mod)
            self.assertEqual(settings_mod.ALLOWED_HOSTS, ["example.com"])

    def test_allowed_hosts_empty_when_unset(self):
        env = {k: v for k, v in os.environ.items() if k != "ALLOWED_HOSTS"}
        with mock.patch.dict(os.environ, env, clear=True):
            from importlib import reload
            import config.settings as settings_mod

            reload(settings_mod)
            self.assertEqual(settings_mod.ALLOWED_HOSTS, [])

    def test_whitenoise_middleware_present(self):
        from django.conf import settings

        self.assertIn(
            "whitenoise.middleware.WhiteNoiseMiddleware", settings.MIDDLEWARE
        )

    def test_static_root_configured(self):
        from django.conf import settings

        self.assertTrue(hasattr(settings, "STATIC_ROOT"))
        self.assertIsNotNone(settings.STATIC_ROOT)

    def test_whitenoise_storage_configured(self):
        from django.conf import settings

        self.assertIn("staticfiles", settings.STORAGES)
        self.assertEqual(
            settings.STORAGES["staticfiles"]["BACKEND"],
            "whitenoise.storage.CompressedManifestStaticFilesStorage",
        )
