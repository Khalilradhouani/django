from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline
from .models import *


# Register your models here.

@admin.register(user)
class CustomUserAdmin(UserAdmin):
    # creation form: username + password (hashed by UserAdmin) + first name, last name, email
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )


@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(doctor)
class doctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'licence_number', 'phone')
    list_filter = ('specialities',)
    search_fields = ('licence_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialities',)
    # same layout for "Ajouter" and "Modifier"; no password here (it would be saved in clear text)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('licence_number', 'phone', 'specialities')}),
    )


@admin.register(patient)
class patientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
