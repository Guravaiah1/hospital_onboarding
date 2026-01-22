from django.db import models
from hospital.models import Hospital


class Department(models.Model):
    hospital = models.ForeignKey(
        Hospital,
        on_delete=models.CASCADE,
        related_name='departments'
    )

    name = models.CharField(max_length=200)
    short_description = models.CharField(max_length=150)
    overview = models.TextField()

    appointment_duration_minutes = models.PositiveIntegerField()
    consultation_fee = models.PositiveIntegerField()

    banner_image = models.ImageField(upload_to='departments/banners/')
    icon_image = models.ImageField(upload_to='departments/icons/')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.hospital.name}"

class Treatment(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='treatments'
    )

    name = models.CharField(max_length=200)
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.department.name})"
