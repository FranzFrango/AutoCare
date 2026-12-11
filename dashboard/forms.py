from django import forms
from django.contrib.auth import get_user_model
from vehicles.models import Vehicle

User = get_user_model()


class CustomerEditForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'phone']


class MechanicEditForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'phone']


class VehicleEditForm(forms.ModelForm):

    class Meta:
        model = Vehicle
        fields = [
            'owner',
            'vehicle_type',
            'brand',
            'model',
            'registration_number',
            'year',
        ]