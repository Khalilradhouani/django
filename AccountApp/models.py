from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class user(AbstractUser):
    pass


class doctor(user):
    phone = models.CharField(max_length=8)
    licence_number = models.CharField(max_length=6, unique=True)
    specialities = models.ManyToManyField('Speciality', related_name='doctors', blank=True)

    class Meta:
        verbose_name = 'doctor'
        verbose_name_plural = 'doctors'


class patient(user):
    phone = models.CharField(max_length=8)
    birth_date = models.DateField()
    national_id = models.CharField(max_length=8, unique=True)

    class Meta:
        verbose_name = 'patient'
        verbose_name_plural = 'patients'


class Speciality(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'speciality'
        verbose_name_plural = 'specialities'

    def __str__(self):
        return self.name
