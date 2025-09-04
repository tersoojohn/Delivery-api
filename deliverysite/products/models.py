from django.db import models

# Create your models here.
class Manufacturer(models.Model):
    name = models.CharField(max_length=100, null=False)
    license_number = models.CharField(max_length=20, null=False)

class Product(models.Model):
    title = models.CharField(max_length=120, null=False)
    price = models.DecimalField(max_digits=9, decimal_places=2, null=False)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, default=2, null=False)
    description = models.TextField(blank=False, null=False)


    @property
    def discount(self):
        return (self.price - 100)

