from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Service


@login_required
def service_list(request):
    services = Service.objects.all().order_by('service_name')

    return render(request, 'services/service_list.html', {
        'services': services
    })