from django.shortcuts import render
from .models import Post

# Create your views here.
def home(request):
    # get all the posts from the database and send them to the template
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})
