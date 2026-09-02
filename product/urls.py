from django.urls import path
from .view import products_list, product_details


app_name = "product"

urlpatterns = [
    path(route="" , view=products_list , name="products_list"),
    path(route='products/<uuid:id>' , view=product_details , name="product_details")
]