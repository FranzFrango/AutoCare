from django import forms
from .models import Booking
from django.utils import timezone


class BookingForm(forms.ModelForm):

    appointment_date = forms.DateTimeField(
        input_formats=['%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local', 'class': 'form-control'},
            format='%Y-%m-%dT%H:%M'
        )
    )

    class Meta:
        model = Booking
        fields = [
            'vehicle',
            'service',
            'appointment_date',
            'problem_description'
        ]

        widgets = {
            'problem_description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Describe the vehicle problem...',
                'class': 'form-control'
            })
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user:
            self.fields['vehicle'].queryset = user.vehicle_set.all()

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data['appointment_date']

        if appointment_date <= timezone.now():
            raise forms.ValidationError(
                'Please select a future appointment date and time.'
            )

        return appointment_date