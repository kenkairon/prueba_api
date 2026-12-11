from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Cliente
from .serializers import ClienteSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    """CRUD de clientes y consultas agrupadas por zona."""

    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    lookup_field = "rut"
    lookup_value_regex = r"[0-9.]+-[0-9Kk]"

    def get_object(self):
        # Permite buscar con o sin puntos y normaliza el RUT de la URL.
        rut = self.kwargs[self.lookup_field].replace(".", "").upper()
        if "-" not in rut and len(rut) > 1:
            rut = f"{rut[:-1]}-{rut[-1]}"
        obj = get_object_or_404(self.get_queryset(), rut=rut)
        self.check_object_permissions(self.request, obj)
        return obj

    @action(
        detail=False,
        methods=["get"],
        url_path=r"zona/(?P<zona>[^/.]+)/cantidad",
    )
    def cantidad_por_zona(self, request, zona=None):
        zona_normalizada = (zona or "").upper()
        if zona_normalizada not in Cliente.Zona.values:
            return Response(
                {"detalle": "La zona debe ser CENTRO, PERIFERIA o COSTA."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        cantidad = Cliente.objects.filter(zona=zona_normalizada).count()
        return Response({"zona": zona_normalizada, "cantidad": cantidad})

    @action(
        detail=False,
        methods=["get"],
        url_path=r"zona/(?P<zona>[^/.]+)",
    )
    def por_zona(self, request, zona=None):
        zona_normalizada = (zona or "").upper()
        if zona_normalizada not in Cliente.Zona.values:
            return Response(
                {"detalle": "La zona debe ser CENTRO, PERIFERIA o COSTA."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        clientes = self.get_queryset().filter(zona=zona_normalizada)
        return Response(self.get_serializer(clientes, many=True).data)
