from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q
from .forms import CustomerEditForm, MechanicEditForm, VehicleEditForm

from bookings.models import Booking
from vehicles.models import Vehicle

User = get_user_model()


def is_admin(user):
    return user.is_authenticated and (
        user.is_superuser or user.role == 'admin'
    )


# ADMIN DASHBOARD

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):

    recent_orders = Booking.objects.select_related(
        'customer', 'vehicle', 'service'
    ).order_by('-created_at')[:5]

    context = {
        'total_customers': User.objects.filter(role='customer').count(),
        'total_vehicles': Vehicle.objects.count(),
        'total_orders': len(recent_orders),
        'pending_orders': Booking.objects.filter(status='Pending').count(),
        'completed_orders': Booking.objects.filter(status='Completed').count(),
        'rejected_orders': Booking.objects.filter(status='Rejected').count(),
        'recent_orders': recent_orders,
    }

    return render(request, 'admin_dashboard/dashboard.html', context)


# ALL ORDERS

@login_required
@user_passes_test(is_admin)
def all_orders(request):

    orders = Booking.objects.select_related(
        'customer', 'vehicle', 'service', 'mechanic'
    ).order_by('-created_at')

    search = request.GET.get('search', '')

    if search:
        orders = orders.filter(
            Q(customer__username__icontains=search) |
            Q(vehicle__registration_number__icontains=search) |
            Q(service__service_name__icontains=search) |
            Q(id__icontains=search)
        )

    status = request.GET.get('status', '')

    if status:
        orders = orders.filter(status=status)

    context = {
        'orders': orders,
        'search': search,
        'selected_status': status,
        'statuses': Booking.STATUS_CHOICES,
    }

    return render(request, 'admin_dashboard/orders.html', context)


# ALL CUSTOMERS

@login_required
@user_passes_test(is_admin)
def all_customers(request):

    customers = User.objects.filter(
        role='customer'
    ).order_by('-date_joined')

    search = request.GET.get('search', '')

    if search:
        customers = customers.filter(
            Q(username__icontains=search) |
            Q(email__icontains=search) |
            Q(phone__icontains=search)
        )

    return render(
        request,
        'admin_dashboard/customers.html',
        {
            'customers': customers,
            'search': search,
        }
    )


# DELETE CUSTOMER

@login_required
@user_passes_test(is_admin)
def delete_customer(request, customer_id):

    if request.method == 'POST':

        customer = get_object_or_404(
            User,
            id=customer_id,
            role='customer'
        )

        username = customer.username
        customer.delete()

        messages.success(
            request,
            f'Customer {username} deleted successfully.'
        )

    return redirect('customers')


# UPDATE ORDER STATUS

@login_required
@user_passes_test(is_admin)
def update_order_status(request, order_id):

    if request.method == 'POST':

        order = get_object_or_404(Booking, id=order_id)

        new_status = request.POST.get('status')

        valid_statuses = dict(Booking.STATUS_CHOICES)

        if new_status in valid_statuses:
            order.status = new_status
            order.save()
            messages.success(request, 'Order status updated successfully.')
        else:
            messages.error(request, 'Invalid order status.')

    return redirect('orders')


# ALL VEHICLES

@login_required
@user_passes_test(is_admin)
def all_vehicles(request):

    vehicles = Vehicle.objects.select_related(
        'owner'
    ).all().order_by('-id')

    return render(
        request,
        'admin_dashboard/vehicles.html',
        {'vehicles': vehicles}
    )


# DELETE VEHICLE

@login_required
@user_passes_test(is_admin)
def delete_vehicle(request, vehicle_id):

    if request.method == 'POST':

        vehicle = get_object_or_404(Vehicle, id=vehicle_id)

        registration = vehicle.registration_number
        vehicle.delete()

        messages.success(
            request,
            f'Vehicle {registration} deleted successfully.'
        )

    return redirect('vehicles')


# ALL MECHANICS

@login_required
@user_passes_test(is_admin)
def all_mechanics(request):

    mechanics = User.objects.filter(
        role='mechanic'
    ).order_by('-id')

    return render(
        request,
        'admin_dashboard/mechanics.html',
        {'mechanics': mechanics}
    )


# DELETE MECHANIC

@login_required
@user_passes_test(is_admin)
def delete_mechanic(request, mechanic_id):

    if request.method == 'POST':

        mechanic = get_object_or_404(
            User,
            id=mechanic_id,
            role='mechanic'
        )

        username = mechanic.username
        mechanic.delete()

        messages.success(
            request,
            f'Mechanic {username} deleted successfully.'
        )

    return redirect('mechanics')


# ALL PAYMENTS

@login_required
@user_passes_test(is_admin)
def all_payments(request):

    orders = Booking.objects.filter(
        status='Completed'
    ).select_related(
        'customer', 'vehicle', 'service'
    )

    return render(
        request,
        'admin_dashboard/payments.html',
        {'orders': orders}
    )
# EDIT CUSTOMER

@login_required
@user_passes_test(is_admin)
def edit_customer(request, customer_id):

    customer = get_object_or_404(
        User, id=customer_id, role='customer'
    )

    form = CustomerEditForm(
        request.POST or None,
        instance=customer
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer updated successfully.')
            return redirect('customers')

    return render(request, 'admin_dashboard/edit_customer.html', {
        'form': form,
        'customer': customer
    })


# EDIT MECHANIC

@login_required
@user_passes_test(is_admin)
def edit_mechanic(request, mechanic_id):

    mechanic = get_object_or_404(
        User, id=mechanic_id, role='mechanic'
    )

    form = MechanicEditForm(
        request.POST or None,
        instance=mechanic
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Mechanic updated successfully.')
            return redirect('mechanics')

    return render(request, 'admin_dashboard/edit_mechanic.html', {
        'form': form,
        'mechanic': mechanic
    })


# EDIT VEHICLE

@login_required
@user_passes_test(is_admin)
def edit_vehicle(request, vehicle_id):

    vehicle = get_object_or_404(Vehicle, id=vehicle_id)

    form = VehicleEditForm(
        request.POST or None,
        instance=vehicle
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehicle updated successfully.')
            return redirect('vehicles')

    return render(request, 'admin_dashboard/edit_vehicle.html', {
        'form': form,
        'vehicle': vehicle
    })
# STAFF PERMISSION

def is_staff_member(user):
    return user.is_authenticated and user.role == 'staff'


# STAFF - ALL CUSTOMERS

@login_required
@user_passes_test(is_staff_member)
def staff_customers(request):

    customers = User.objects.filter(
        role='customer'
    ).order_by('-date_joined')

    return render(request, 'staff_dashboard/customers.html', {
        'customers': customers
    })


# STAFF - ALL VEHICLES

@login_required
@user_passes_test(is_staff_member)
def staff_vehicles(request):

    vehicles = Vehicle.objects.select_related(
        'owner'
    ).all().order_by('-id')

    return render(request, 'staff_dashboard/vehicles.html', {
        'vehicles': vehicles
    })


# STAFF - ALL MECHANICS

@login_required
@user_passes_test(is_staff_member)
def staff_mechanics(request):

    mechanics = User.objects.filter(
        role='mechanic'
    ).order_by('-id')

    return render(request, 'staff_dashboard/mechanics.html', {
        'mechanics': mechanics
    })


# STAFF - EDIT CUSTOMER

@login_required
@user_passes_test(is_staff_member)
def staff_edit_customer(request, customer_id):

    customer = get_object_or_404(
        User, id=customer_id, role='customer'
    )

    form = CustomerEditForm(
        request.POST or None,
        instance=customer
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer updated successfully.')
            return redirect('staff_customers')

    return render(request, 'staff_dashboard/edit_customer.html', {
        'form': form,
        'customer': customer
    })


# STAFF - DELETE CUSTOMER

@login_required
@user_passes_test(is_staff_member)
def staff_delete_customer(request, customer_id):

    if request.method == 'POST':
        customer = get_object_or_404(
            User, id=customer_id, role='customer'
        )
        customer.delete()
        messages.success(request, 'Customer deleted successfully.')

    return redirect('staff_customers')


# STAFF - EDIT VEHICLE

@login_required
@user_passes_test(is_staff_member)
def staff_edit_vehicle(request, vehicle_id):

    vehicle = get_object_or_404(Vehicle, id=vehicle_id)

    form = VehicleEditForm(
        request.POST or None,
        instance=vehicle
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehicle updated successfully.')
            return redirect('staff_vehicles')

    return render(request, 'staff_dashboard/edit_vehicle.html', {
        'form': form,
        'vehicle': vehicle
    })


# STAFF - DELETE VEHICLE

@login_required
@user_passes_test(is_staff_member)
def staff_delete_vehicle(request, vehicle_id):

    if request.method == 'POST':
        vehicle = get_object_or_404(Vehicle, id=vehicle_id)
        vehicle.delete()
        messages.success(request, 'Vehicle deleted successfully.')

    return redirect('staff_vehicles')


# STAFF - EDIT MECHANIC

@login_required
@user_passes_test(is_staff_member)
def staff_edit_mechanic(request, mechanic_id):

    mechanic = get_object_or_404(
        User, id=mechanic_id, role='mechanic'
    )

    form = MechanicEditForm(
        request.POST or None,
        instance=mechanic
    )

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Mechanic updated successfully.')
            return redirect('staff_mechanics')

    return render(request, 'staff_dashboard/edit_mechanic.html', {
        'form': form,
        'mechanic': mechanic
    })


# STAFF - DELETE MECHANIC

@login_required
@user_passes_test(is_staff_member)
def staff_delete_mechanic(request, mechanic_id):

    if request.method == 'POST':
        mechanic = get_object_or_404(
            User, id=mechanic_id, role='mechanic'
        )
        mechanic.delete()
        messages.success(request, 'Mechanic deleted successfully.')

    return redirect('staff_mechanics')