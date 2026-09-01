from django.shortcuts import render
from ..models.productModel import Product

def products_list (request):
    products = Product.objects.all()
    context = {
        "products" : products
    }
    return render(request=request , template_name="product/products_list.html" , context=context)