from django.shortcuts import render
from silk.profiling.profiler import silk_profile
from .models import Post

# Create your views here.
# silk_profile times this function and its queries, shown on the /silk/profiling/ page
@silk_profile(name='Home page')
def home(request):
    # get all the posts from the database and send them to the template
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})
