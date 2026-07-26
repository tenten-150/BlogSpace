from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from blog.models import Post

User = get_user_model()


class UserLoginTest(TestCase):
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


class UserRegistrationTest(TestCase):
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


class BlogPostCreationTest(TestCase):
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


class AccessibilityTest(TestCase):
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


class PostSearchTest(TestCase):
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
