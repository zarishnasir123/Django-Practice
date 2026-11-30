from django.db import models
from django.utils import timezone

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=200)
    desc = models.TextField()
    # today's date is filled in by itself, but another date can be given too
    publish_date = models.DateField(default=timezone.localdate)
    # one author can write many posts, and author.posts.all() gives all of them (related_name)
    # CASCADE: when an author is deleted, their posts are deleted too
    # null=True because the 8 posts we already have don't have an author yet,
    # and blank=True lets the admin form leave it empty
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True, blank=True, related_name='posts')

    def __str__(self):
        return self.title
