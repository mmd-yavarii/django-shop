from django.urls import path
from .view import products_list


app_name = "product"

urlpatterns = [
    path(route="products/" , view=products_list , name="products_list"),
]