from django.shortcuts import render
from .models import Product

# Create your views here.
def home(request):
    # no .using('product_db') here, the router reads Product from product_db by itself
    products = Product.objects.all()
    return render(request, 'product/home.html', {'products': products})
