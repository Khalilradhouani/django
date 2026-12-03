from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

# Create your models here.


class status(models.TextChoices):
    PENDING = 'Pending', 'Pending'
    CONFIRMED = 'Confirmed', 'Confirmed'
    CANCELLED = 'Cancelled', 'Cancelled'


class Appointment(models.Model):
    reason = models.TextField()
    duration_minutes = models.DurationField()
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=status.choices, default=status.PENDING)
    # status=models.CharField(max_length=10,choices=[status.PENDING,status.CONFIRMED,status.CANCELLED],default=status.PENDING)
    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE
    )
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(['pdf'])])


    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date'
            )
        ]

        ordering = ['appointment_date']

    def __str__(self):
        date = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M') if self.appointment_date else '?'
        return f"{self.patient} - Dr {self.doctor} - {date}"


    def clean(self):
        super().clean()

        if self.appointment_date:
            date_changed = self._state.adding

            if not self._state.adding and self.pk:
                old = Appointment.objects.filter(pk=self.pk).first()

                if old:
                    date_changed = (
                        old.appointment_date != self.appointment_date
                    )

            if date_changed and self.appointment_date <= timezone.now():
                raise ValidationError({
                    'appointment_date':
                    "The appointment date must be in the future."
                })
