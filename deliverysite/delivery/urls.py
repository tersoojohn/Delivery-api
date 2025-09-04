from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('api-token-auth/', obtain_auth_token),
    path('delivery/', views.add_list_deliveries, name='delivery'),
    path('update/<str:pk>/', views.update_delivery, name='update-delivery'),
    path('delete-delivery/<str:pk>/', views.delete_delivery, name='delete-delivery'),
]

