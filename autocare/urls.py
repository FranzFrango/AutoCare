from django.contrib import admin
from django.urls import path, include
from accounts.views import RoleBasedLoginView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/login/', RoleBasedLoginView.as_view(), name='login'),

    # Customer vehicle URLs MUST COME BEFORE dashboard URLs
    path('vehicles/', include('vehicles.urls')),

    path('', include('dashboard.urls')),
    path('', include('accounts.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('services/', include('services.urls')),
    path('bookings/', include('bookings.urls')),
]