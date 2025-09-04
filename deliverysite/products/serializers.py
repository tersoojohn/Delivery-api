from rest_framework import serializers
from .models import Product, Manufacturer
from . import validators

class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    title = serializers.CharField(validators=[validators.unique_product_validator])
    class Meta:
        model = Product
        fields = [
            'title',
            'price',
            'manufacturer',
            'description',
        ]
