"""Fill the database with sample specialities, doctors and patients.

Usage:  python manage.py seed

Safe to run several times: existing rows (matched by name / username) are reused.
All sample doctors and patients get the same password: see SAMPLE_PASSWORD below.
"""
from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from AccountApp.models import Speciality, doctor, patient

SAMPLE_PASSWORD = "Test1234!"

SPECIALITIES = [
    "Cardiology",
    "Dermatology",
    "Pediatrics",
    "General Medicine",
    "Neurology",
    "Ophthalmology",
]

DOCTORS = [
    # username, first, last, licence, phone, specialities
    ("dr.benali", "Sami", "Ben Ali", "100001", "20111111", ["Cardiology", "General Medicine"]),
    ("dr.trabelsi", "Amira", "Trabelsi", "100002", "20222222", ["Dermatology"]),
    ("dr.gharbi", "Youssef", "Gharbi", "100003", "20333333", ["Pediatrics", "General Medicine"]),
    ("dr.mansouri", "Leila", "Mansouri", "100004", "20444444", ["Neurology"]),
    ("dr.jaziri", "Karim", "Jaziri", "100005", "20555555", ["Ophthalmology"]),
]

PATIENTS = [
    # username, first, last, national_id, phone, birth_date
    ("ahmed.saidi", "Ahmed", "Saidi", "09876501", "50111111", date(1985, 4, 12)),
    ("fatma.khelifi", "Fatma", "Khelifi", "09876502", "50222222", date(1992, 9, 3)),
    ("mohamed.hamdi", "Mohamed", "Hamdi", "09876503", "50333333", date(1978, 1, 25)),
    ("ines.bouazizi", "Ines", "Bouazizi", "09876504", "50444444", date(2001, 6, 18)),
    ("omar.chebbi", "Omar", "Chebbi", "09876505", "50555555", date(2015, 11, 30)),
    ("sarra.mejri", "Sarra", "Mejri", "09876506", "50666666", date(1965, 2, 7)),
]


class Command(BaseCommand):
    help = "Create sample specialities, doctors and patients."

    @transaction.atomic
    def handle(self, *args, **options):
        specs = {}
        for name in SPECIALITIES:
            specs[name], _ = Speciality.objects.get_or_create(name=name)

        for username, first, last, licence, phone, spec_names in DOCTORS:
            d, created = doctor.objects.get_or_create(
                username=username,
                defaults=dict(
                    first_name=first,
                    last_name=last,
                    email=f"{username}@cabinet.test",
                    licence_number=licence,
                    phone=phone,
                ),
            )
            if created:
                d.set_password(SAMPLE_PASSWORD)
                d.save()
            d.specialities.set([specs[n] for n in spec_names])

        for username, first, last, nid, phone, birth in PATIENTS:
            p, created = patient.objects.get_or_create(
                username=username,
                defaults=dict(
                    first_name=first,
                    last_name=last,
                    email=f"{username}@mail.test",
                    national_id=nid,
                    phone=phone,
                    birth_date=birth,
                ),
            )
            if created:
                p.set_password(SAMPLE_PASSWORD)
                p.save()

        self.stdout.write(self.style.SUCCESS(
            f"{Speciality.objects.count()} specialities, "
            f"{doctor.objects.count()} doctors, "
            f"{patient.objects.count()} patients in the database."
        ))
