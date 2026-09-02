from django.shortcuts import render
from ..models.productModel import Product

def product_details (request, id):
    product = Product.published.get(id=id)

    context = {
        "product" : product
    }

    return render(request, "product/product_details.html", context)