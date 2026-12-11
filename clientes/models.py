from django.core.validators import RegexValidator
from django.db import models


class Cliente(models.Model):
    class Zona(models.TextChoices):
        CENTRO = "CENTRO", "Centro"
        PERIFERIA = "PERIFERIA", "Periferia"
        COSTA = "COSTA", "Costa"

    rut = models.CharField(
        "RUT",
        max_length=12,
        unique=True,
        validators=[
            RegexValidator(
                regex=r"^\d{7,8}-[0-9K]$",
                message="Ingrese un RUT válido en formato 12345678-9.",
            )
        ],
    )
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    fecha_ingreso = models.DateField()
    zona = models.CharField(max_length=10, choices=Zona.choices)
    observacion = models.TextField(blank=True, default="")

    class Meta:
        ordering = ["nombre", "rut"]
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):
        return f"{self.nombre} ({self.rut})"
