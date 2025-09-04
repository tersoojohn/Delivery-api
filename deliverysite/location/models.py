from django.db import models

# Create your models here.
class State(models.Model):
    name = models.CharField(max_length=60)
    
    def __str__(self):
        return self.name

class Country(models.Model):
    name = models.CharField(max_length=60)
    
    def __str__(self):
        return self.name
    
class Location(models.Model):
    address = models.CharField(max_length=150, null=False)
    state = models.ForeignKey(State, on_delete=models.CASCADE, null=False)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=False)