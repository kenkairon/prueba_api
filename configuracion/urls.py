from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path


def inicio(request):
    return redirect("/api/")

urlpatterns = [
    path("", inicio, name="inicio"),
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path("api/", include("clientes.urls")),
]
