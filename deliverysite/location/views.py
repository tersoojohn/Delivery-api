from rest_framework import generics

from .models import State, Country, Location
from .serializers import *

class AddAndListState(generics.ListCreateAPIView):
    queryset = State.objects.all()
    serializer_class = StateSerializer

class UpdateState(generics.RetrieveUpdateAPIView):
    queryset = State.objects.all()
    serializer_class = StateSerializer

class RemoveState(generics.DestroyAPIView):
    queryset = State.objects.all()
    serializer_class = StateSerializer


class AddAndListCountry(generics.ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer

class UpdateCountry(generics.RetrieveUpdateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer

class RemoveCountry(generics.DestroyAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class AddAndListLocation(generics.ListCreateAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer

class UpdateLocation(generics.RetrieveUpdateAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer

class RemoveLocation(generics.DestroyAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer