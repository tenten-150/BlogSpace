from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import CreateView, DetailView, ListView

from blog import selectors, services
from blog.forms import PostForm, RegistrationForm
from blog.models import Post


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        query = self.request.GET.get("q")
        if query:
            return selectors.search_posts(query=query)
        return selectors.get_posts()

    def get_template_names(self):
        if self.request.headers.get("HX-Request"):
            return ["blog/post_list_fragment.html"]
        return [self.template_name]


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
        post = services.create_post(
            title=form.cleaned_data["title"],
            body=form.cleaned_data["body"],
            author=self.request.user,
        )
        self.object = post
        return redirect(post.get_absolute_url())


class AuthorPostListView(LoginRequiredMixin, ListView):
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
        login(self.request, self.object)
        return response
