from django.contrib import admin

from blog.models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "created_at"]
    search_fields = ["title", "body"]
    list_filter = ["created_at", "author"]
    readonly_fields = ["created_at", "updated_at"]
