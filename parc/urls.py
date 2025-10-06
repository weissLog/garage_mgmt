from django.urls import path
from . import views

app_name = 'parc'

urlpatterns = [
    path('', views.home, name='home'),
    
    # Car URLs
    path('cars/', views.car_list, name='car_list'),
    path('cars/add/', views.car_create, name='car_create'),
    path('cars/<int:pk>/', views.car_detail, name='car_detail'),
    path('cars/<int:pk>/edit/', views.car_update, name='car_update'),
    path('cars/<int:pk>/delete/', views.car_delete, name='car_delete'),
    
    # Motorcycle URLs
    path('motorcycles/', views.motorcycle_list, name='motorcycle_list'),
    path('motorcycles/add/', views.motorcycle_create, name='motorcycle_create'),
    path('motorcycles/<int:pk>/', views.motorcycle_detail, name='motorcycle_detail'),
    path('motorcycles/<int:pk>/edit/', views.motorcycle_update, name='motorcycle_update'),
    path('motorcycles/<int:pk>/delete/', views.motorcycle_delete, name='motorcycle_delete'),
]