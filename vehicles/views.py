from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Vehicle
from .forms import VehicleForm


@login_required
def vehicle_list(request):
    vehicles = Vehicle.objects.filter(owner=request.user)

    print("VEHICLE COUNT:", vehicles.count())

    return render(request, 'vehicles/vehicle_list.html', {
        'vehicles': vehicles
    })


# ADD VEHICLE
@login_required
def add_vehicle(request):

    if request.user.role != 'customer':
        return redirect('role_redirect')

    if request.method == 'POST':
        form = VehicleForm(request.POST)

        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()

            messages.success(request, 'Vehicle added successfully!')
            return redirect('vehicle_list')

    else:
        form = VehicleForm()

    return render(request, 'vehicles/vehicle_form.html', {
        'form': form,
        'title': 'Add Vehicle'
    })


# EDIT VEHICLE
@login_required
def edit_vehicle(request, vehicle_id):

    if request.user.role != 'customer':
        return redirect('role_redirect')

    vehicle = get_object_or_404(
        Vehicle,
        id=vehicle_id,
        owner=request.user
    )

    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)

        if form.is_valid():
            form.save()
            messages.success(request, 'Vehicle updated successfully!')
            return redirect('vehicle_list')

    else:
        form = VehicleForm(instance=vehicle)

    return render(request, 'vehicles/vehicle_form.html', {
        'form': form,
        'title': 'Edit Vehicle'
    })


# DELETE VEHICLE
@login_required
def delete_vehicle(request, vehicle_id):

    if request.user.role != 'customer':
        return redirect('role_redirect')

    vehicle = get_object_or_404(
        Vehicle,
        id=vehicle_id,
        owner=request.user
    )

    if request.method == 'POST':
        vehicle.delete()
        messages.success(request, 'Vehicle deleted successfully!')

    return redirect('vehicle_list')