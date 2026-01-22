from django.urls import path, include
from django.contrib import admin
from doctor.api.booking_api import (
    BookAppointmentAPIView,
    AvailableAppointmentSlotsAPIView,
    MyAppointmentsAPIView,
    CancelAppointmentAPIView,
    RescheduleAppointmentAPIView,
)
from doctor.api.dashboard_api import DoctorTodayAppointmentsAPIView

urlpatterns = [
    path(
        'book-appointment/',
        BookAppointmentAPIView.as_view(),
        name='book-appointment'
    ),
    path(
        'available-slots/',
        AvailableAppointmentSlotsAPIView.as_view(),
        name='available-slots'
    ),
    path(
        'my-appointments/',
        MyAppointmentsAPIView.as_view(),
        name='my-appointments'
    ),
    path(
        'cancel-appointment/',
        CancelAppointmentAPIView.as_view(),
        name='cancel-appointment'
    ),
    path(
        'reschedule-appointment/', 
        RescheduleAppointmentAPIView.as_view(), 
        name='reschedule-appointment'
    ),
    path(
    'dashboard/today-appointments/',
    DoctorTodayAppointmentsAPIView.as_view(),
    name='doctor-today-appointments'
    ),
]