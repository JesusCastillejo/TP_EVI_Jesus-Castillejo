# Registro EVI — TP Integrador Entornos Virtualizados (2026)

Proyecto práctico para la materia **Entornos Virtualizados (EVI)** de la carrera **TUTI (UTN)**. Consiste en una API mínima desarrollada con FastAPI que recibe y consulta registros guardados en una base de datos **PostgreSQL**, orquestada con **Docker Compose** y construida a partir de un `Dockerfile` propio.

## Qué hace el proyecto
- **`api` (FastAPI + Uvicorn):** expone `GET /health` para verificar salud y conexión a la base, `POST /registros` para guardar un mensaje, y `GET /registros` para listar los registros almacenados.
- **`db` (PostgreSQL 16 Alpine):** almacena los registros en la tabla `registros` dentro de un volumen persistente (`pgdata`).

## Requisitos previos
- **Docker Desktop** (o Docker Engine + Docker Compose v2) instalado y corriendo.
- **Git** o **GitHub Desktop** para clonar/descargar el repositorio.

## Cómo desplegar el proyecto en otra máquina

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone [https://github.com/TU_USUARIO/evi-tp-integrador.git](https://github.com/TU_USUARIO/evi-tp-integrador.git)
   cd evi-tp-integrador
