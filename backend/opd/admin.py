from django.contrib import admin
from .models import Medicine, Prescription, PrescriptionItem

class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'date', 'created_by')
    search_fields = ('patient__name', 'created_by')
    inlines = [PrescriptionItemInline]

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'strength', 'unit')
    search_fields = ('name',)

