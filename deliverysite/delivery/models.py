from django.db import models
from products.models import Product
from location.models import Location
# Create your models here.


class Delivery(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=False)
    location = models.ForeignKey(Location, on_delete=models.CASCADE, null=False)
    height = models.DecimalField(max_digits=5, decimal_places=2)
    width = models.DecimalField(max_digits=5, decimal_places=2)
