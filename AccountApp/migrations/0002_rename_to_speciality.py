from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("AccountApp", "0001_initial"),
    ]

    operations = [
        migrations.RenameModel("Specialty", "Speciality"),
        migrations.RenameField("doctor", "license_number", "licence_number"),
        migrations.RenameField("doctor", "specialties", "specialities"),
        migrations.AlterField(
            model_name="doctor",
            name="licence_number",
            field=models.CharField(max_length=6, unique=True),
        ),
        migrations.AlterField(
            model_name="doctor",
            name="phone",
            field=models.CharField(max_length=8),
        ),
        migrations.AlterField(
            model_name="doctor",
            name="specialities",
            field=models.ManyToManyField(
                blank=True, related_name="doctors", to="AccountApp.speciality"
            ),
        ),
        migrations.AlterField(
            model_name="patient",
            name="phone",
            field=models.CharField(max_length=8),
        ),
        migrations.AlterField(
            model_name="patient",
            name="national_id",
            field=models.CharField(max_length=8, unique=True),
        ),
        migrations.AlterModelOptions(
            name="doctor",
            options={"verbose_name": "doctor", "verbose_name_plural": "doctors"},
        ),
        migrations.AlterModelOptions(
            name="patient",
            options={"verbose_name": "patient", "verbose_name_plural": "patients"},
        ),
        migrations.AlterModelOptions(
            name="speciality",
            options={"verbose_name": "speciality", "verbose_name_plural": "specialities"},
        ),
    ]
