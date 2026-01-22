from datetime import datetime, timedelta
from django.utils import timezone

from doctor.models import (
    Doctor,
    DoctorSchedule,
    DoctorTimeSlot,
    DoctorBookingConfig,
    AppointmentSlot,
)


DAY_MAP = {
    0: 'MON',
    1: 'TUE',
    2: 'WED',
    3: 'THU',
    4: 'FRI',
    5: 'SAT',
    6: 'SUN',
}


def generate_slots_for_doctor(doctor: Doctor, date):
    """
    Generate appointment slots for a doctor on a given date.
    """

    # 1. Determine day of week
    weekday_code = DAY_MAP[date.weekday()]

    # 2. Fetch schedule
    try:
        schedule = DoctorSchedule.objects.get(
            doctor=doctor,
            day=weekday_code,
            is_active=True
        )
    except DoctorSchedule.DoesNotExist:
        return []

    # 3. Fetch booking config
    try:
        booking_config = doctor.booking_config
    except DoctorBookingConfig.DoesNotExist:
        return []

    slot_duration = timedelta(minutes=booking_config.slot_duration_minutes)

    created_slots = []

    # 4. Loop through time ranges
    time_ranges = schedule.time_slots.all()

    for time_range in time_ranges:
        start_dt = datetime.combine(date, time_range.start_time)
        end_dt = datetime.combine(date, time_range.end_time)

        current = start_dt

        while current + slot_duration <= end_dt:
            slot_start = current.time()
            slot_end = (current + slot_duration).time()

            slot, created = AppointmentSlot.objects.get_or_create(
                doctor=doctor,
                date=date,
                start_time=slot_start,
                end_time=slot_end,
                defaults={
                    'max_bookings': booking_config.max_appointments_per_slot,
                    'consultation_fee': booking_config.consultation_fee,
                }
            )

            if created:
                created_slots.append(slot)

            current += slot_duration

    return created_slots
