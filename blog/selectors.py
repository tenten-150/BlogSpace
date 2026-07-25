from django.shortcuts import get_object_or_404

from blog.models import Post


def get_posts():
    return Post.objects.select_related("author").all()


def get_post(*, pk: int):
    return get_object_or_404(Post.objects.select_related("author"), pk=pk)


def get_posts_by_author(*, author):
    return Post.objects.select_related("author").filter(author=author)
