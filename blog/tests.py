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
