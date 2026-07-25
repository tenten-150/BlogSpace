from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DetailView, ListView

from blog import selectors
from blog.forms import PostForm, RegistrationForm
from blog.models import Post


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        return selectors.get_posts()


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"
    pk_url_kwarg = "pk"

    def get_queryset(self):
        return selectors.get_posts()


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_create.html"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class AuthorPostListView(ListView):
    model = Post
    template_name = "blog/author_posts.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        author = self.request.user
        return selectors.get_posts_by_author(author=author)


class RegistrationView(CreateView):
    form_class = RegistrationForm
    template_name = "blog/registration.html"
    success_url = "/"

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.user)
        return response
