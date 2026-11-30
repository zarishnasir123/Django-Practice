from django.shortcuts import render
from .models import Post

# Create your views here.
def home(request):
    # no .using('blog_db') here, the router reads Post from blog_db by itself
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})
