
---

## 2. `docs/arquitectura.md`

```markdown
# Arquitectura del proyecto

## Diagrama de componentes y red

```text
[Cliente / PowerShell / curl]
          │
          │ HTTP (puerto publicado 8000 -> 8000/tcp)
          ▼
+-----------------------------------+
| Contenedor: api (FastAPI/Uvicorn) |
| - Usuario no root: appuser        |
| - Red: backend_net                |
+-----------------+-----------------+
                  │
                  │ TCP interno (puerto 5432, NO publicado al host)
                  ▼
+-----------------------------------+
| Contenedor: db (PostgreSQL 16)    |
| - Red: backend_net                |
| - Healthcheck: pg_isready         |
+-----------------+-----------------+
                  │
                  │ Montaje en /var/lib/postgresql/data
                  ▼
[Volumen Docker: pgdata]
