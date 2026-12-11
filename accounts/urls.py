from django.urls import path
from . import views

urlpatterns = [
    path('staff/', views.staff_dashboard, name='staff_dashboard'),

    path('customer/', views.customer_dashboard, name='customer_dashboard'),

    path('role-redirect/', views.role_redirect, name='role_redirect'),

    path('register/', views.register, name='register'),
    path('mechanic/', views.mechanic_dashboard, name='mechanic_dashboard'),
]