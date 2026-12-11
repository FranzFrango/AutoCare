from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.urls import reverse
from bookings.models import Booking
from django.contrib.auth import get_user_model

User = get_user_model()


class RoleBasedLoginView(LoginView):

    template_name = 'registration/login.html'

    def get_success_url(self):
        role = self.request.user.role

        if role == 'admin':
            return reverse('dashboard')
        elif role == 'staff':
            return reverse('staff_dashboard')
        elif role == 'mechanic':
            return reverse('mechanic_dashboard')
        elif role == 'customer':
            return reverse('customer_dashboard')

        return reverse('login')


@login_required
def staff_dashboard(request):

    if request.user.role not in ['staff', 'mechanic']:
        messages.error(request, 'Access denied!')
        return redirect('role_redirect')

    bookings = Booking.objects.exclude(
    status='Cancelled'
    ).select_related(
        'customer', 'vehicle', 'service', 'mechanic'
    ).order_by('-created_at')

    mechanics = User.objects.filter(
        role='mechanic',
        is_active=True
    )

    context = {
        'total_bookings': bookings.count(),
        'pending_bookings': bookings.filter(status='Pending').count(),
        'completed_bookings': bookings.filter(status='Completed').count(),
        'bookings': bookings,
        'mechanics': mechanics,
    }

    return render(request, 'staff_dashboard/dashboard.html', context)


@login_required
@login_required
def role_redirect(request):
    role = request.user.role

    if role == 'admin':
        return redirect('dashboard')
    elif role == 'staff':
        return redirect('staff_dashboard')
    elif role == 'mechanic':
        return redirect('mechanic_dashboard')
    elif role == 'customer':
        return redirect('customer_dashboard')

    return redirect('login')

@login_required
def customer_dashboard(request):

    if request.user.role != 'customer':
        messages.error(request, 'Access denied!')
        return redirect('role_redirect')

    return render(request, 'customer_dashboard/dashboard.html')
from django.contrib.auth import get_user_model
User = get_user_model()


def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'registration/register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'registration/register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'registration/register.html')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role='customer',
            phone=phone
        )

        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')

    return render(request, 'registration/register.html')

@login_required
def mechanic_dashboard(request):
    if request.user.role != 'mechanic':
        messages.error(request, 'Access denied!')
        return redirect('role_redirect')

    bookings = Booking.objects.filter(
        mechanic=request.user
    ).select_related(
        'customer', 'vehicle', 'service'
    ).order_by('-created_at')

    context = {
        'total_jobs': bookings.count(),
        'pending_jobs': bookings.filter(status='Assigned').count(),
        'completed_jobs': bookings.filter(status='Completed').count(),
        'bookings': bookings,
    }

    return render(
        request,
        'mechanic_dashboard/dashboard.html',
        context
    )