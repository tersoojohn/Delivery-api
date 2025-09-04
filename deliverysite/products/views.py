from rest_framework import generics
from .models import Product, Manufacturer
from .serializers import ProductSerializer, ManufacturerSerializer

# Create your views here.

class ListAndCreateProduct(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

listandcreateproduct = ListAndCreateProduct.as_view()

class DetailProduct(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # lookup_field = "pk"

productdetail = DetailProduct.as_view()

class UpdateProduct(generics.RetrieveUpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # lookup_field = 'pk'

updateProduct = UpdateProduct.as_view()

class DeleteProduct(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "pk"

deleteproduct = DeleteProduct.as_view()


class ListAndCreateManufacturer(generics.ListCreateAPIView):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer

list_create_manufacturer = ListAndCreateManufacturer.as_view()

class UpdateManufacturer(generics.RetrieveUpdateAPIView):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer

update_manufacturer = UpdateManufacturer.as_view()