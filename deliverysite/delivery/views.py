from rest_framework import generics
from .models import Delivery
from .serializers import DeliverySerializer
from rest_framework.authentication import TokenAuthentication


class AddAndListDeliveries(generics.ListCreateAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    authentication_classes = [TokenAuthentication]

add_list_deliveries = AddAndListDeliveries.as_view()

class UpdateDelivery(generics.UpdateAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    authentication_classes = [TokenAuthentication]

update_delivery = UpdateDelivery.as_view()


class DeleteDelivery(generics.DestroyAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    authentication_classes = [TokenAuthentication]

delete_delivery = DeleteDelivery.as_view()