from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Booking
from .forms import BookingForm

User = get_user_model()


# CUSTOMER BOOKING
@login_required
def create_booking(request):
    if request.user.role != 'customer':
        return redirect('role_redirect')

    if request.method == 'POST':
        form = BookingForm(request.POST, user=request.user)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.payment_method = 'Cash on Delivery'
            booking.payment_status = 'Pending'
            booking.save()

            messages.success(request, 'Service booked successfully!')
            return redirect('my_bookings')
    else:
        form = BookingForm(user=request.user)

    return render(request, 'bookings/booking_form.html', {
        'form': form
    })


# CUSTOMER BOOKING HISTORY
@login_required
def my_bookings(request):
    if request.user.role != 'customer':
        return redirect('role_redirect')

    bookings = Booking.objects.filter(
        customer=request.user
    ).exclude(
        status='Cancelled'
    ).select_related(
        'vehicle', 'service', 'mechanic'
    ).order_by('-created_at')

    return render(request, 'bookings/my_bookings.html', {
        'bookings': bookings
    })


# CANCEL BOOKING
@login_required
@require_POST
def cancel_booking(request, booking_id):
    if request.user.role != 'customer':
        return redirect('role_redirect')

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    if booking.status == 'Pending':
        booking.status = 'Cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully!')
    else:
        messages.error(request, 'Only pending bookings can be cancelled.')

    return redirect('my_bookings')


# STAFF ACCESS CHECK
def is_staff_member(user):
    return user.is_authenticated and user.role == 'staff'


# APPROVE BOOKING
@login_required
@require_POST
def approve_booking(request, booking_id):
    if not is_staff_member(request.user):
        return redirect('role_redirect')

    booking = get_object_or_404(Booking, id=booking_id)

    if booking.status == 'Pending':
        booking.status = 'Approved'
        booking.save()
        messages.success(request, 'Booking approved successfully!')
    else:
        messages.error(request, 'This booking cannot be approved.')

    return redirect('staff_dashboard')


# REJECT BOOKING
@login_required
@require_POST
def reject_booking(request, booking_id):
    if not is_staff_member(request.user):
        return redirect('role_redirect')

    booking = get_object_or_404(Booking, id=booking_id)

    if booking.status == 'Pending':
        booking.status = 'Rejected'
        booking.save()
        messages.success(request, 'Booking rejected successfully!')
    else:
        messages.error(request, 'This booking cannot be rejected.')

    return redirect('staff_dashboard')


# ASSIGN MECHANIC
@login_required
@require_POST
def assign_mechanic(request, booking_id):
    if not is_staff_member(request.user):
        return redirect('role_redirect')

    booking = get_object_or_404(Booking, id=booking_id)

    mechanic_id = request.POST.get('mechanic')

    mechanic = get_object_or_404(
        User,
        id=mechanic_id,
        role='mechanic',
        is_active=True
    )

    if booking.status in ['Approved', 'Assigned']:
        booking.mechanic = mechanic
        booking.status = 'Assigned'
        booking.save()
        messages.success(request, 'Mechanic assigned successfully!')
    else:
        messages.error(request, 'Approve the booking before assigning a mechanic.')

    return redirect('staff_dashboard')


# COMPLETE BOOKING HELPER
def complete_booking(booking):
    booking.status = 'Completed'
    booking.completed_at = timezone.now()
    booking.payment_method = 'Cash on Delivery'
    booking.payment_status = 'Completed'
    booking.save()


# STAFF UPDATE SERVICE STATUS
@login_required
@require_POST
def update_booking_status(request, booking_id):
    if not is_staff_member(request.user):
        return redirect('role_redirect')

    booking = get_object_or_404(Booking, id=booking_id)
    new_status = request.POST.get('status')

    if booking.status == 'Assigned' and new_status == 'In Progress':
        booking.status = 'In Progress'
        booking.save()
        messages.success(request, 'Service started successfully!')

    elif booking.status == 'In Progress' and new_status == 'Completed':
        complete_booking(booking)
        messages.success(request, 'Booking completed successfully!')

    else:
        messages.error(request, 'Invalid booking status update.')

    return redirect('staff_dashboard')


# MECHANIC UPDATE STATUS
@login_required
@require_POST
def mechanic_update_status(request, booking_id):
    if request.user.role != 'mechanic':
        return redirect('role_redirect')

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        mechanic=request.user
    )

    new_status = request.POST.get('status')

    if booking.status == 'Assigned' and new_status == 'In Progress':
        booking.status = 'In Progress'
        booking.save()
        messages.success(request, 'Job started successfully!')

    elif booking.status == 'In Progress' and new_status == 'Completed':
        complete_booking(booking)
        messages.success(request, 'Job marked as completed!')

    else:
        messages.error(request, 'Invalid status update.')

    return redirect('mechanic_dashboard')