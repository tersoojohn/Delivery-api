from django.contrib import admin
from .models import State, Country, Location

# Register your models here.
admin.site.register(State)
admin.site.register(Country)
admin.site.register(Location)