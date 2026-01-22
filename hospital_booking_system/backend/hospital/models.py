from django.db import models


class Hospital(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    description = models.TextField(blank=True)
    phone = models.CharField(max_length=20)
    website = models.URLField(blank=True)

    min_booking_minutes = models.PositiveIntegerField(default=60)
    booking_end_time = models.TimeField()

    image = models.ImageField(upload_to='hospitals/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
