from django.db import models
from .productModel import Product

# managers 
class MainManager (models.Manager):
    def by_product (self , product_id):
        return self.filter(product__id = product_id)

# models
class Stock (models.Model):
    qty = models.PositiveIntegerField()
    color = models.CharField(help_text="hexad code")
    product = models.ForeignKey(Product , on_delete=models.CASCADE , related_name="stocks")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = MainManager()

    def __str__ (self):
        return f"{self.color} | {self.qty}"