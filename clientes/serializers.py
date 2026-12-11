import re

from rest_framework import serializers

from .models import Cliente


class ClienteSerializer(serializers.ModelSerializer):
    fecha_ingreso = serializers.DateField(input_formats=["%d-%m-%Y", "%Y-%m-%d"],format="%d-%m-%Y")
    
     

    class Meta:
        model = Cliente
        fields = [
            "id",
            "rut",
            "nombre",
            "direccion",
            "telefono",
            "fecha_ingreso",
            "zona",
            "observacion",
        ]
        read_only_fields = ["id"]

    def validate_rut(self, value):
        rut = re.sub(r"[.\s]", "", value).upper()
        if "-" not in rut and len(rut) > 1:
            rut = f"{rut[:-1]}-{rut[-1]}"
        if not re.fullmatch(r"\d{7,8}-[0-9K]", rut):
            raise serializers.ValidationError("Ingrese un RUT válido, por ejemplo 12345678-9.")
        return rut
