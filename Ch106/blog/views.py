from django.shortcuts import render
from .models import Post

# Create your views here.
def home(request):
    # newest posts first
    posts = Post.objects.order_by('-publish_date')
    return render(request, 'blog/home.html', {'posts': posts})
