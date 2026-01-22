from django.db import models
from hospital.models import Hospital
from department.models import Department


class Doctor(models.Model):
    hospital = models.ForeignKey(
        Hospital,
        on_delete=models.CASCADE,
        related_name='doctors'
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='doctors'
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    profile_photo = models.ImageField(
        upload_to='doctors/photos/',
        blank=True,
        null=True
    )

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    specialty = models.CharField(max_length=150)
    qualifications = models.CharField(max_length=255)

    years_of_experience = models.PositiveIntegerField()

    bio = models.TextField(blank=True)

    languages_spoken = models.CharField(
        max_length=255,
        help_text='Comma separated values, e.g. English, Hindi'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"

class DoctorSchedule(models.Model):
    DAY_CHOICES = [
        ('MON', 'Monday'),
        ('TUE', 'Tuesday'),
        ('WED', 'Wednesday'),
        ('THU', 'Thursday'),
        ('FRI', 'Friday'),
        ('SAT', 'Saturday'),
        ('SUN', 'Sunday'),
    ]

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    day = models.CharField(max_length=3, choices=DAY_CHOICES)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.doctor} - {self.get_day_display()}"

class DoctorTimeSlot(models.Model):
    schedule = models.ForeignKey(
        DoctorSchedule,
        on_delete=models.CASCADE,
        related_name='time_slots'
    )

    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.start_time} - {self.end_time}"

class DoctorBookingConfig(models.Model):
    doctor = models.OneToOneField(
        Doctor,
        on_delete=models.CASCADE,
        related_name='booking_config'
    )

    slot_duration_minutes = models.PositiveIntegerField(default=15)
    max_appointments_per_slot = models.PositiveIntegerField(default=1)
    consultation_fee = models.PositiveIntegerField()

    def __str__(self):
        return f"Booking config for {self.doctor}"

class AppointmentSlot(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='appointment_slots'
    )

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    max_bookings = models.PositiveIntegerField()
    current_bookings = models.PositiveIntegerField(default=0)

    consultation_fee = models.PositiveIntegerField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.doctor} | {self.date} {self.start_time}-{self.end_time}"

class Appointment(models.Model):
    STATUS_CHOICES = (
        ('BOOKED', 'Booked'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    )

    appointment_slot = models.ForeignKey(
        AppointmentSlot,
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    patient_name = models.CharField(max_length=100)
    patient_phone = models.CharField(max_length=15)
    patient_email = models.EmailField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='BOOKED'
    )

    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} | {self.appointment_slot}"
