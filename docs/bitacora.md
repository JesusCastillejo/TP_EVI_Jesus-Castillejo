
---

## 3. `docs/bitacora.md`

```markdown
# Bitácora del proyecto (Máx. 1 carilla)

- **Autoría:** Estudiante — EVI (TUTI–UTN).
- **Herramienta / fuente:** Asistente de IA (conversación de guía paso a paso) y documentación de Docker Compose / PostgreSQL.

## Decisión 1: Esperar `service_healthy` en `db` antes de usar `api` y no exponer el puerto `5432` al host
- **Consulta / fuente:** Configuración de `healthcheck` con `pg_isready` y `depends_on` con `condition: service_healthy` en `compose.yaml`, manteniendo `5432` solo en la red interna `backend_net`.
- **Qué acepté / descarté y por qué:** Acepté `service_healthy` porque `depends_on` simple solo espera que el contenedor arranque, no que PostgreSQL esté listo para aceptar conexiones; descarté publicar `5432` al host porque la API se comunica por `backend_net` y no necesito exponer la base al sistema anfitrión.
- **Prueba propia:**
  - *Esperado:* `db` pasa a `healthy`, `api` inicia después y responde en `localhost:8000`, y los datos siguen tras `docker compose down` + `docker compose up -d`.
  - *Observado:* `docker compose ps` mostró `db` `(healthy)` y `api` `Up`. Al recrear, una primera consulta con `curl` (alias `Invoke-WebRequest` en PowerShell) cerró la conexión, y al verificar con `Invoke-RestMethod http://localhost:8000/registros` devolvió `id: 1, mensaje: "primer dato de prueba"`.
  - *Conclusión:* La red interna y el volumen `pgdata` funcionaron; en PowerShell conviene usar `Invoke-RestMethod` o `curl.exe` en lugar del alias `curl`.

## Decisión 2: Respaldo lógico con `pg_dump` y recuperación con `psql`
- **Consulta / fuente:** Exportar la base con `pg_dump` hacia `backups/respaldo.sql` y restaurar con `psql` tras vaciar la tabla.
- **Qué acepté / descarté y por qué:** Acepté `pg_dump` en texto SQL porque es simple de leer y verificar para un TP; descarté depender solo de recrear contenedores porque un borrado de datos dentro de la tabla (`TRUNCATE`) o la pérdida del volumen requiere un respaldo externo.
- **Prueba propia:**
  - *Esperado:* Generar `backups/respaldo.sql`, vaciar `registros` y recuperar la fila original con `psql`.
  - *Observado:* `pg_dump` generó el dump con `CREATE TABLE` y la fila `primer dato de prueba`; tras `TRUNCATE`, la consulta quedó vacía, y al restaurar con `psql`, `Invoke-RestMethod http://localhost:8000/registros` volvió a mostrar el registro `1`.
  - *Conclusión:* La recuperación funciona, con el límite de que se pierden cambios posteriores al último `pg_dump`.
