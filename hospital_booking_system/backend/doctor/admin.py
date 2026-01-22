from django.contrib import admin
from .models import (
    Doctor,
    DoctorSchedule,
    DoctorTimeSlot,
    DoctorBookingConfig,
    AppointmentSlot,
    Appointment,
)



from datetime import date
from doctor.services.slot_generator import generate_slots_for_doctor

def generate_today_slots(modeladmin, request, queryset):
    today = date.today()

    for doctor in queryset:
        generate_slots_for_doctor(doctor, today)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'department',
        'hospital',
        'years_of_experience'
    )
    list_filter = ('hospital', 'department')
    search_fields = ('first_name', 'last_name', 'email')
    actions = [generate_today_slots]


class DoctorTimeSlotInline(admin.TabularInline):
    model = DoctorTimeSlot
    extra = 1


class DoctorScheduleInline(admin.TabularInline):
    model = DoctorSchedule
    extra = 1


@admin.register(DoctorSchedule)
class DoctorScheduleAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'day', 'is_active')
    list_filter = ('day', 'is_active')

@admin.register(DoctorBookingConfig)
class DoctorBookingConfigAdmin(admin.ModelAdmin):
    list_display = (
        'doctor',
        'slot_duration_minutes',
        'max_appointments_per_slot',
        'consultation_fee',
    )


@admin.register(AppointmentSlot)
class AppointmentSlotAdmin(admin.ModelAdmin):
    list_display = (
        'doctor',
        'date',
        'start_time',
        'end_time',
        'current_bookings',
        'max_bookings',
        'is_active',
    )
    list_filter = ('date', 'doctor')

@admin.register(DoctorTimeSlot)
class DoctorTimeSlotAdmin(admin.ModelAdmin):
    list_display = ('schedule', 'start_time', 'end_time')
    list_filter = ('schedule__day',)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'patient_name',
        'patient_phone',
        'appointment_slot',
        'status',
        'booked_at',
    )
    list_filter = ('status', 'appointment_slot__date')
    search_fields = ('patient_name', 'patient_phone')
