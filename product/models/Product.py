from django.db import models
from django.contrib.auth.models import User

from uuid import uuid4
from decimal import Decimal


# managers 
class MainManager (models.Manager):
    def delete (self):
        return self.update(status=Product.Status.ARCHIVED)

    def by_user (self , username):
        return self.filter(owner__username = username)

    
class PublishedManager (models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status = Product.Status.PUBLISHED)

    def by_user (self , username):
        return self.filter(owner__username = username)


# model 
class Product (models.Model):
    id = models.UUIDField(default=uuid4 , editable=False , primary_key=True)
    title = models.CharField(max_length=250)
    description = models.TextField(null=True , blank=True)
    price = models.DecimalField(max_digits=5 , decimal_places=2, help_text="us dollars")
    discount = models.IntegerField(default=0)
    owner = models.ForeignKey(User , on_delete=models.CASCADE , related_name="products")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True )

    class Status (models.TextChoices):
        DRAFT = ("DR" , "drft")
        PUBLISHED = ("PB" , "published")
        REJECTED = ("RJ" , "rejected")
        ARCHIVED = ("RA" , "archived")

    status = models.CharField(max_length=2 , choices=Status.choices , default=Status.DRAFT)

    objects = MainManager()
    published = PublishedManager()

    def __str__ (self):
        return self.title

    def delete (self , *args , **kwargs):
        self.status = self.Status.ARCHIVED
        self.save()

    @property
    def final_price(self):
        discount = Decimal(self.discount) / Decimal("100")
        return self.price * (Decimal("1") - discount)

    class Meta :
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at'])
        ]
        verbose_name = "product"
        verbose_name_plural = "products"