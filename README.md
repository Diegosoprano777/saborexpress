# SaborExpress_ADSO – Sistema de Gestión de Pedidos y Restaurante

**GAES 5** · Tecnólogo ADSO · Ficha 3293664 · CBA Mosquera
**Integrantes:** Diego Alejandro · Joseph Nicolas Torres

**Stack:** Django + Django REST Framework + MySQL 8.4 + phpMyAdmin (misma arquitectura del Laboratorio 8), orquestados con Docker Compose.

| Servicio  | Contenedor                | URL / Puerto                      |
|-----------|---------------------------|-----------------------------------|
| `web`     | web_saborexpress_django   | http://localhost:8000             |
| `db`      | mysql_saborexpress_db     | localhost:3309 (interno 3306)     |
| `phpmyadmin` | phpmyadmin_saborexpress | http://localhost:8081           |

Enlaces útiles:
- Swagger (CRUD): http://localhost:8000/api/docs/
- API JSON: http://localhost:8000/api/ordenes/
- Admin Django: http://localhost:8000/admin/

---

## 1. Requisitos del reto y dónde se cumplen

| Requisito                                      | Archivo                                                      |
|------------------------------------------------|--------------------------------------------------------------|
| `.env` y `.dockerignore`                       | `.env`, `.env.example`, `.dockerignore`, `.gitignore`        |
| Servicio web con Dockerfile multi-stage        | `Dockerfile` (python:3.12 → python:3.12-slim, usuario no root) |
| Servicio db MySQL 8.4 + healthcheck + volumen | `docker-compose.yml` (`mysqladmin ping`, `datos_mysql_saborexpress`) |
| Servicio de administración                     | `phpmyadmin` |
| Migraciones automáticas                        | `entrypoint.sh` (`makemigrations` → `migrate` → `collectstatic` → gunicorn) |
| Tabla `OrdenPedido` (9 campos)                 | `pedidos/models.py`                                          |
| CRUD desde Swagger                             | `pedidos/views.py` (ModelViewSet) + `drf-spectacular`        |

---

## 2. Levantar el proyecto

En PowerShell, dentro de la carpeta `saborexpress-adso`:

```powershell
docker compose up --build -d                                   # 📸 compilación + 3 contenedores
docker compose ps                                              # 📸 db en estado (healthy)
docker compose logs -f web                                     # 📸 "Applying pedidos.0001_initial... OK" + Gunicorn (Ctrl+C)
docker compose exec web python manage.py createsuperuser       # 📸
```

### phpMyAdmin
1. Abre http://localhost:8081 → Usuario `root` / Contraseña `RootSabor2026*`.
2. Entra a la base `db_saborexpress` → tabla `pedidos_ordenpedido` → pestaña **Examinar** 📸

---

## 3. Guion de la sustentación (prueba en vivo)

Abre **http://localhost:8000/api/docs/**.

### Paso A – Crear 3 órdenes (POST `/api/ordenes/`)
En Swagger: **POST /api/ordenes/ → Try it out**, pega cada JSON y presiona **Execute** (respuesta esperada: **201**).

```json
{
  "codigo_orden": "ORD-001",
  "numero_mesa": 3,
  "mesero_responsable": "Diego Alejandro",
  "plato_principal": "Bandeja paisa",
  "bebida": "Limonada de coco",
  "observaciones_cocina": "Sin chicharrón",
  "subtotal": "38000.00",
  "propina_incluida": true,
  "estado_orden": "En Preparación"
}
```
```json
{
  "codigo_orden": "ORD-002",
  "numero_mesa": 5,
  "mesero_responsable": "Joseph Nicolas",
  "plato_principal": "Ajiaco santafereño",
  "bebida": "Jugo de mora",
  "observaciones_cocina": "",
  "subtotal": "32000.00",
  "propina_incluida": false,
  "estado_orden": "En Preparación"
}
```
```json
{
  "codigo_orden": "ORD-003",
  "numero_mesa": 8,
  "mesero_responsable": "Diego Alejandro",
  "plato_principal": "Sancocho de gallina",
  "bebida": "Gaseosa",
  "observaciones_cocina": "Extra aguacate",
  "subtotal": "29500.00",
  "propina_incluida": true,
  "estado_orden": "Entregado"
}
```
**GET /api/ordenes/** (o abrir http://localhost:8000/api/ordenes/ en el navegador) debe mostrar `"total_registros": 3` 📸

### Paso B – Eliminar una orden (DELETE `/api/ordenes/{id}/`)
**DELETE** con `id = 3` → respuesta **204 No Content** 📸

### Paso C – Modificar otra orden (PUT `/api/ordenes/{id}/`)
**PUT** con `id = 1`. El PUT exige enviar **todos** los campos:
```json
{
  "codigo_orden": "ORD-001",
  "numero_mesa": 3,
  "mesero_responsable": "Diego Alejandro",
  "plato_principal": "Bandeja paisa",
  "bebida": "Limonada de coco",
  "observaciones_cocina": "Sin chicharrón. Cliente pagó en efectivo",
  "subtotal": "38000.00",
  "propina_incluida": true,
  "estado_orden": "Pagado"
}
```
Respuesta **200** con `"estado_orden": "Pagado"` 📸

> Los `id` dependen del orden en que creen las órdenes. Revisen el GET antes de borrar o modificar.

### Paso D – Prueba de persistencia
```powershell
docker compose down        # 📸 se eliminan contenedores y red (NO el volumen)
docker compose up -d       # 📸 todo vuelve a levantar
```
Recarga **GET /api/ordenes/** y phpMyAdmin: deben quedar **solo 2 órdenes**: ORD-001 (Pagado) y ORD-002 📸

> ⚠️ **No usen `docker compose down -v`** en la sustentación: el `-v` borra el volumen y se pierden los datos.

### Alternativa sin Swagger (PowerShell)
```powershell
$api = "http://localhost:8000/api/ordenes/"
Invoke-RestMethod $api                                     # GET
Invoke-RestMethod "$($api)3/" -Method Delete               # DELETE
```

---

## 4. Validaciones incluidas (para mostrar si el instructor pregunta)
- `codigo_orden` repetido → **400** (campo único).
- `estado_orden` distinto de *En Preparación / Entregado / Pagado* → **400**.
- `numero_mesa` ≤ 0 o `subtotal` negativo → **400**.

## 5. Problemas comunes
- **Contenedores del Laboratorio 8 encendidos:** usan los mismos puertos. Apágalos antes: `docker stop web_biblio_django phpmyadmin_biblio mysql_biblio_db`.
- **Puerto ocupado (8000, 3309 u 8081):** cambia el número de la izquierda en `ports`.
- **`exec /app/entrypoint.sh: no such file or directory`:** el archivo quedó con saltos de línea CRLF de Windows. El `sed` del Dockerfile lo corrige; reconstruye con `docker compose up --build -d`.
- **El servicio web se reinicia en bucle:** revisa `docker compose logs web`. Casi siempre es una credencial del `.env` mal escrita.
- **Cambiaste credenciales del `.env` después del primer arranque:** MySQL solo las toma la primera vez. Ejecuta `docker compose down -v` (esto borra los datos) y vuelve a levantar.

---

## 6. Integración Continua (Laboratorio #9 - Jenkins)
- **Servidor CI:** Jenkins LTS en Docker (`servidor_jenkins`, volumen persistente `jenkins_home_gaes`, puerto `8080`).
- **Tarea Freestyle:** `CI_SaborExpress_ADSO` conectada a `main` mediante Token PAT (`credenciales-github-gaes`).
- **Trigger automático:** `Poll SCM` cada 2 minutos (`*/2 * * * *`).
- **Auditoría CI:** Valida `Dockerfile`, `docker-compose.yml`, `requirements.txt`, `manage.py`, `entrypoint.sh` y el modelo `OrdenPedido`.

