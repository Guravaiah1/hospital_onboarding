from django.db import transaction
from django.core.exceptions import ValidationError

from doctor.models import Appointment, AppointmentSlot


@transaction.atomic
def book_appointment(
    appointment_slot: AppointmentSlot,
    patient_name: str,
    patient_phone: str,
    patient_email: str = None
):
    """
    Safely book an appointment for a given slot.
    Prevents overbooking using database transaction.
    """

    # Lock the slot row for update
    slot = AppointmentSlot.objects.select_for_update().get(
        id=appointment_slot.id
    )

    if slot.current_bookings >= slot.max_bookings:
        raise ValidationError("This slot is fully booked.")

    appointment = Appointment.objects.create(
        appointment_slot=slot,
        patient_name=patient_name,
        patient_phone=patient_phone,
        patient_email=patient_email,
        status='BOOKED'
    )

    slot.current_bookings += 1
    slot.save()

    return appointment
@transaction.atomic
def cancel_appointment(appointment_id: int):
    """
    Safely cancel an appointment and free the slot.
    """

    try:
        appointment = Appointment.objects.select_for_update().get(
            id=appointment_id
        )
    except Appointment.DoesNotExist:
        raise ValidationError("Appointment does not exist.")

    if appointment.status == 'CANCELLED':
        raise ValidationError("Appointment is already cancelled.")

    slot = appointment.appointment_slot

    # Update appointment status
    appointment.status = 'CANCELLED'
    appointment.save()

    # Restore slot availability
    if slot.current_bookings > 0:
        slot.current_bookings -= 1
        slot.save()

    return appointment
@transaction.atomic
def reschedule_appointment(appointment_id: int, new_slot_id: int):
    """
    Safely reschedule an appointment to a new slot.
    """

    try:
        appointment = Appointment.objects.select_for_update().get(
            id=appointment_id
        )
    except Appointment.DoesNotExist:
        raise ValidationError("Appointment does not exist.")

    if appointment.status == 'CANCELLED':
        raise ValidationError("Cancelled appointment cannot be rescheduled.")

    old_slot = appointment.appointment_slot

    try:
        new_slot = AppointmentSlot.objects.select_for_update().get(
            id=new_slot_id,
            is_active=True
        )
    except AppointmentSlot.DoesNotExist:
        raise ValidationError("New appointment slot is invalid or inactive.")

    if new_slot.current_bookings >= new_slot.max_bookings:
        raise ValidationError("New slot is fully booked.")

    # Free old slot
    if old_slot.current_bookings > 0:
        old_slot.current_bookings -= 1
        old_slot.save()

    # Assign new slot
    appointment.appointment_slot = new_slot
    appointment.status = 'BOOKED'
    appointment.save()

    # Consume new slot
    new_slot.current_bookings += 1
    new_slot.save()

    return appointment