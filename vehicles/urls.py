from django.urls import path
from . import views

urlpatterns = [
    path('', views.vehicle_list, name='vehicle_list'),
    path('add/', views.add_vehicle, name='add_vehicle'),

    path(
        'edit/<int:vehicle_id>/',
        views.edit_vehicle,
        name='customer_edit_vehicle'
    ),

    path(
        'delete/<int:vehicle_id>/',
        views.delete_vehicle,
        name='customer_delete_vehicle'
    ),
]