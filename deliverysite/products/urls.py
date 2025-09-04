from django.urls import path
from . import views

urlpatterns = [
    path('', views.listandcreateproduct, name="products"),
    path('<str:pk>/detail/', views.productdetail, name='product-detail'),
    path('<str:pk>/update/', views.updateProduct, name='update-product'),
    path('<str:pk>/delete/', views.deleteproduct, name='delete-product'),
    path('<str:pk>/update-manufacturer/', views.update_manufacturer, name='update-manufacturer'),
    path('manufacturer/', views.list_create_manufacturer, name='manufacturer'),
]