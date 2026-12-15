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
