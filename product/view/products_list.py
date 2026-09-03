
from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q

from ..models.productModel import Product


def products_list(request):

    filter_kwargs = {}

    discount = request.GET.get("discount")
    category = request.GET.get("category")
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")
    search = request.GET.get("search")


    if discount == "True":
        filter_kwargs["discount__gt"] = 0

    if category:
        filter_kwargs["category"] = category

    if min_price:
        filter_kwargs["price__gte"] = min_price

    if max_price:
        filter_kwargs["price__lte"] = max_price


    products = Product.published.filter(**filter_kwargs)


    if search:
        products = products.filter(
            Q(title__icontains=search)
            | Q(description__icontains=search)
        )

    page_num = int(request.GET.get("page", 1))

    paginator = Paginator(products, 8)

    categories = list(set(
        Product.objects
        .values_list("category", flat=True)
        .distinct()
    ))

    context = {
        "products": paginator.get_page(page_num),
        "categories": categories,
        "discount": discount,
        "page_info": {
            "curr": page_num,
            "max": paginator.num_pages,
        },
        "filters": {
            "category": category,
            "min_price": min_price,
            "max_price": max_price,
            "search": search,
            "discount": discount,
        },
    }

    return render(request,"product/products_list.html",context,)
