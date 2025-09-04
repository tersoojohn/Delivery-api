from django.urls import path
from . import views

urlpatterns = [
    # State views Urls
    path('state/', views.AddAndListState.as_view(), name='state'),
    path('state-update/<str:pk>/', views.UpdateState.as_view(), name='state-update'),
    path('remove-state/<str:pk>/', views.RemoveState.as_view(), name='remove-state'),

    # Country Views Urls
    path('country/', views.AddAndListCountry.as_view(), name='country'),
    path('country-update/<str:pk>/', views.UpdateCountry.as_view(), name='country-update'),
    path('remove-country/<str:pk>/', views.RemoveCountry.as_view(), name='remove-country'),

    # Location Views Urls
    path('location/', views.AddAndListLocation.as_view(), name='state'),
    path('location-update/<str:pk>/', views.UpdateLocation.as_view(), name='state-update'),
    path('remove-location/<str:pk>/', views.RemoveLocation.as_view(), name='remove-location'),
]