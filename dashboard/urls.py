from django.urls import path
from . import views

urlpatterns = [
    # ADMIN PAGES
    path('', views.admin_dashboard, name='dashboard'),
    path('orders/', views.all_orders, name='orders'),
    path('customers/', views.all_customers, name='customers'),
    path('admin-vehicles/', views.all_vehicles, name='vehicles'),
    path('mechanics/', views.all_mechanics, name='mechanics'),
    path('payments/', views.all_payments, name='payments'),

    # ADMIN EDIT AND DELETE
    path('delete-customer/<int:customer_id>/', views.delete_customer, name='delete_customer'),
    path('delete-vehicle/<int:vehicle_id>/', views.delete_vehicle, name='delete_vehicle'),
    path('delete-mechanic/<int:mechanic_id>/', views.delete_mechanic, name='delete_mechanic'),

    path('edit-customer/<int:customer_id>/', views.edit_customer, name='edit_customer'),
    path('edit-vehicle/<int:vehicle_id>/', views.edit_vehicle, name='edit_vehicle'),
    path('edit-mechanic/<int:mechanic_id>/', views.edit_mechanic, name='edit_mechanic'),

    path('update-order/<int:order_id>/', views.update_order_status, name='update_order_status'),

    # STAFF MANAGEMENT PAGES
    path('staff/customers/', views.staff_customers, name='staff_customers'),
    path('staff/vehicles/', views.staff_vehicles, name='staff_vehicles'),
    path('staff/mechanics/', views.staff_mechanics, name='staff_mechanics'),

    # STAFF EDIT AND DELETE
    path('staff/edit-customer/<int:customer_id>/', views.staff_edit_customer, name='staff_edit_customer'),
    path('staff/delete-customer/<int:customer_id>/', views.staff_delete_customer, name='staff_delete_customer'),

    path('staff/edit-vehicle/<int:vehicle_id>/', views.staff_edit_vehicle, name='staff_edit_vehicle'),
    path('staff/delete-vehicle/<int:vehicle_id>/', views.staff_delete_vehicle, name='staff_delete_vehicle'),

    path('staff/edit-mechanic/<int:mechanic_id>/', views.staff_edit_mechanic, name='staff_edit_mechanic'),
    path('staff/delete-mechanic/<int:mechanic_id>/', views.staff_delete_mechanic, name='staff_delete_mechanic'),
]