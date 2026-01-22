from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from doctor.models import Appointment


class DoctorTodayAppointmentsAPIView(APIView):
    """
    GET API to list today's booked appointments for a doctor
    """

    def get(self, request):
        doctor_id = request.query_params.get('doctor_id')

        if not doctor_id:
            return Response(
                {"error": "doctor_id query parameter is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        today = date.today()

        appointments = Appointment.objects.filter(
            appointment_slot__doctor_id=doctor_id,
            appointment_slot__date=today,
            status='BOOKED'
        ).select_related(
            'appointment_slot',
            'appointment_slot__doctor'
        ).order_by('appointment_slot__start_time')

        data = []

        for appointment in appointments:
            slot = appointment.appointment_slot
            data.append({
                "appointment_id": appointment.id,
                "patient_name": appointment.patient_name,
                "patient_phone": appointment.patient_phone,
                "start_time": slot.start_time,
                "end_time": slot.end_time,
                "consultation_fee": slot.consultation_fee,
            })

        return Response(data, status=status.HTTP_200_OK)
