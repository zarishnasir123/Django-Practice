from django.contrib import admin
from django.urls import path
# both files are called views, so each one gets its own name with "as"
from blog import views as blog_views
from product import views as product_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', blog_views.home, name='blog_home'),
    path('product/', product_views.home, name='product_home'),
]
