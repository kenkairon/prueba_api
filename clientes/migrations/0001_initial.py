from django.core.validators import RegexValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Cliente",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                (
                    "rut",
                    models.CharField(
                        max_length=12,
                        unique=True,
                        verbose_name="RUT",
                        validators=[RegexValidator(message="Ingrese un RUT válido en formato 12345678-9.", regex="^\\d{7,8}-[0-9K]$")],
                    ),
                ),
                ("nombre", models.CharField(max_length=100)),
                ("direccion", models.CharField(max_length=200)),
                ("telefono", models.CharField(max_length=20)),
                ("fecha_ingreso", models.DateField()),
                ("zona", models.CharField(choices=[("CENTRO", "Centro"), ("PERIFERIA", "Periferia"), ("COSTA", "Costa")], max_length=10)),
                ("observacion", models.TextField(blank=True, default="")),
            ],
            options={"verbose_name": "cliente", "verbose_name_plural": "clientes", "ordering": ["nombre", "rut"]},
        ),
    ]
