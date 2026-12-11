# API REST de clientes

Proyecto Django REST Framework para administrar clientes con autenticación por sesión.
La configuración inicial usa SQLite. La base `db.sqlite3` se crea al ejecutar las migraciones.

## Inicio

```powershell
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Inicia sesión en `http://127.0.0.1:8000/api-auth/login/` para usar la API. Los endpoints están bajo `/api/`.

## Endpoints

- `GET /api/clientes/` lista clientes; `POST /api/clientes/` agrega.
- `GET /api/clientes/{rut}/` busca por RUT; `DELETE /api/clientes/{rut}/` elimina.
- `GET /api/clientes/zona/{zona}/` lista clientes de CENTRO, PERIFERIA o COSTA.
- `GET /api/clientes/zona/{zona}/cantidad/` cuenta clientes de esa zona.

El RUT se recibe sin puntos y con guion opcional (por ejemplo `12345678-9`), se normaliza al guardarlo y debe ser único.

## Cambiar a MySQL más adelante

Instala `mysqlclient` y cambia `DATABASES` en `configuracion/settings.py` por la configuración MySQL comentada al final del archivo. Luego crea la base `Clientes_BD` en MySQL y ejecuta `py manage.py migrate` para crear sus tablas.
