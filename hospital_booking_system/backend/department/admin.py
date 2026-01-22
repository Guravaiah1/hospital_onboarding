from django.contrib import admin
from .models import Department, Treatment


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'hospital', 'consultation_fee')
    list_filter = ('hospital',)

@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'department')
    list_filter = ('department',)
