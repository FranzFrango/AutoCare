from django.db import models
from django.conf import settings


class Vehicle(models.Model):

    VEHICLE_TYPES = (
        ('Car', 'Car'),
        ('Bike', 'Bike'),
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    vehicle_type = models.CharField(
        max_length=20,
        choices=VEHICLE_TYPES
    )

    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    registration_number = models.CharField(
        max_length=20,
        unique=True
    )

    year = models.IntegerField()

    def __str__(self):
        return self.registration_number