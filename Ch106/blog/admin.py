from django.contrib import admin
from .models import Post

# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # the columns shown in the list of posts in admin
    list_display = ['id', 'title', 'publish_date']
