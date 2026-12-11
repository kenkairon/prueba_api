from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("rut", "nombre", "telefono", "fecha_ingreso", "zona")
    search_fields = ("rut", "nombre", "direccion")
    list_filter = ("zona", "fecha_ingreso")
