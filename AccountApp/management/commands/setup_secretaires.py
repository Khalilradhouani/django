"""Section 3.6: create the "Secrétaires" group and the "secretaire1" staff account.

Usage:  python manage.py setup_secretaires

Safe to run several times. The account is created without a usable password:
set it with  python manage.py changepassword secretaire1
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
from django.db import transaction

GROUP_NAME = "Secrétaires"
USERNAME = "secretaire1"

# (app_label, model, actions) -- no "delete" anywhere
PERMISSIONS = [
    ("AppointmentApp", "appointment", ["view", "add", "change"]),
    ("AccountApp", "doctor", ["view"]),
    ("AccountApp", "patient", ["view"]),
    ("AccountApp", "speciality", ["view"]),
]


class Command(BaseCommand):
    help = "Create the 'Secrétaires' group and the 'secretaire1' staff account."

    @transaction.atomic
    def handle(self, *args, **options):
        group, _ = Group.objects.get_or_create(name=GROUP_NAME)
        perms = [
            Permission.objects.get(
                content_type__app_label=app_label,
                codename=f"{action}_{model}",
            )
            for app_label, model, actions in PERMISSIONS
            for action in actions
        ]
        group.permissions.set(perms)

        User = get_user_model()
        account, created = User.objects.get_or_create(username=USERNAME)
        if created:
            account.set_unusable_password()
        account.is_staff = True          # "Statut équipe": can log in to the admin
        account.is_superuser = False     # no "Statut super-utilisateur"
        account.save()
        account.groups.add(group)

        self.stdout.write(self.style.SUCCESS(
            f"Group '{GROUP_NAME}': {', '.join(sorted(p.codename for p in perms))}"
        ))
        self.stdout.write(self.style.SUCCESS(
            f"User '{USERNAME}' {'created' if created else 'updated'} (staff, not superuser)."
        ))
        if not account.has_usable_password():
            self.stdout.write(f"Set its password with: python manage.py changepassword {USERNAME}")
