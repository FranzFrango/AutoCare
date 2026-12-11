from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER
    path('create/', views.create_booking, name='create_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),

    path(
        'cancel/<int:booking_id>/',
        views.cancel_booking,
        name='cancel_booking'
    ),

    # STAFF
    path(
        'approve/<int:booking_id>/',
        views.approve_booking,
        name='approve_booking'
    ),

    path(
        'reject/<int:booking_id>/',
        views.reject_booking,
        name='reject_booking'
    ),

    path(
        'assign-mechanic/<int:booking_id>/',
        views.assign_mechanic,
        name='assign_mechanic'
    ),

    path(
        'update-status/<int:booking_id>/',
        views.update_booking_status,
        name='update_booking_status'
    ),
    path(
    'mechanic-update/<int:booking_id>/',
    views.mechanic_update_status,
    name='mechanic_update_status'
),
]