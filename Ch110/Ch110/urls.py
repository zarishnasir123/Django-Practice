
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # silk's own pages, where the recorded requests are shown
    path('silk/', include('silk.urls', namespace='silk')),
    # all the urls of the blog app (blog/urls.py)
    path('', include('blog.urls')),
]
