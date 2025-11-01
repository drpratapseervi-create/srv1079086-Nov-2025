from django.db import models
from django.utils import timezone

class Medicine(models.Model):
    name = models.CharField(max_length=200)
    composition = models.CharField(max_length=300, blank=True)
    strength = models.CharField(max_length=100, blank=True)
    unit = models.CharField(max_length=20, blank=True)       # e.g., tablet, capsule
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} {self.strength}".strip()

class Prescription(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='opd_prescriptions')
    date = models.DateTimeField(default=timezone.now)
    provisional_diagnosis = models.TextField(blank=True)
    final_diagnosis = models.TextField(blank=True)
    instructions = models.TextField(blank=True)
    created_by = models.CharField(max_length=120, blank=True)  # doctor name
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Rx {self.id} — {self.patient.name} ({self.date.date()})"

class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name='items')
    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT)
    dose = models.CharField(max_length=120, blank=True)        # e.g., 1 tablet
    frequency = models.CharField(max_length=120, blank=True)   # e.g., BD
    duration = models.CharField(max_length=120, blank=True)    # e.g., 5 days
    route = models.CharField(max_length=80, blank=True)        # e.g., oral
    notes = models.CharField(max_length=300, blank=True)

    def __str__(self):
        return f"{self.medicine} — {self.dose} {self.frequency} for {self.duration}"

