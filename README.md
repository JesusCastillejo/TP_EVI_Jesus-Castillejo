# TP_EVI_Jesus-Castillejo — Proyecto Docker (Entornos Virtualizados 2026)

Repositorio: **https://github.com/JesusCastillejo/TP_EVI_Jesus-Castillejo**

Proyecto práctico para la materia **Entornos Virtualizados (EVI)** de la carrera **TUTI (UTN)**. Consiste en una API desarrollada con **FastAPI** y **Uvicorn** que recibe y consulta registros guardados en una base de datos **PostgreSQL** (`postgres:16-alpine`), orquestada con **Docker Compose** y construida a partir de un `Dockerfile` propio.

## Qué hace el proyecto
- **`api` (FastAPI + Uvicorn):** expone `GET /health` para verificar el estado y conexión a la base de datos, `POST /registros` para guardar un mensaje, y `GET /registros` para listar los registros almacenados.
- **`db` (PostgreSQL 16 Alpine):** almacena los registros en la tabla `registros` dentro de un volumen persistente (`pgdata`), conectada a `api` mediante la red interna `backend_net` sin exponer el puerto `5432` al host.

## Requisitos previos
- **Docker Desktop** (o Docker Engine + Docker Compose v2) instalado y en ejecución.
- **Git** o **GitHub Desktop** para clonar o descargar el repositorio.

## Cómo desplegar el proyecto en otra máquina

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone [https://github.com/JesusCastillejo/TP_EVI_Jesus-Castillejo.git](https://github.com/JesusCastillejo/TP_EVI_Jesus-Castillejo.git)
   cd TP_EVI_Jesus-Castillejo

Crear el archivo .env a partir de .env.example:
En Windows (PowerShell):
Copy-Item .env.example .env
En Linux / macOS:
cp .env.example .env
Podés editar .env si querés cambiar valores de prueba (el archivo .env está excluido en .gitignore y no se sube al repositorio).
Construir y levantar los servicios:
docker compose up -d --build
Verificar que los contenedores estén activos:
docker compose ps
El servicio db debería figurar como healthy y api como Up en el puerto 8000 (o el puerto configurado en APP_PORT).
Cómo probar el funcionamiento
Salud del servicio:
En PowerShell:
Invoke-RestMethod http://localhost:8000/health
En Linux / macOS:
curl http://localhost:8000/health
Crear un registro (POST /registros):
En PowerShell:
$body = '{"mensaje":"prueba desde otra pc"}'
Invoke-RestMethod -Uri "http://localhost:8000/registros" -Method Post -Body $body -ContentType "application/json"
En Linux / macOS:
curl -X POST http://localhost:8000/registros -H "Content-Type: application/json" -d '{"mensaje":"prueba desde otra pc"}'
Consultar registros (GET /registros):
En PowerShell:
Invoke-RestMethod http://localhost:8000/registros
En Linux / macOS:
curl http://localhost:8000/registros
Persistencia, respaldo y recuperación
Los datos de PostgreSQL se conservan en el volumen pgdata al recrear contenedores con docker compose down y docker compose up -d (sin -v).
Para generar un respaldo lógico en backups/respaldo.sql (ajustando usuario y base si cambiaste .env):
New-Item -ItemType Directory -Force -Path backups | Out-Null
docker compose exec -T db pg_dump -U evi_user evi_db > backups\respaldo.sql
Documentación adicional
docs/arquitectura.md: diagrama, red backend_net, puertos y volumen pgdata.
docs/bitacora.md: decisiones, pruebas y uso de IA.
docs/rubrica-autoeval.md: autoevaluación en V1 y V2.