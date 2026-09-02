from django.shortcuts import render
from ..models.productModel import Product


def products_list(request):
    products = Product.published.all()

    categories = list(set(Product.objects.values_list("category", flat=True).distinct() ))

    context = {
        "products": products,
        "categories": categories
    }

    return render(request,"product/products_list.html",context)