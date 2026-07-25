from blog.models import Post


def create_post(*, title: str, body: str, author) -> Post:
    post = Post(title=title, body=body, author=author)
    post.full_clean()
    post.save()
    return post
