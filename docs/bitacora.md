
## Decision 1: Esperar `service_healthy` en `db` antes de usar `api` y no exponer el puerto `5432` al host
- *Consulta / fuente: Configuracion de `healthcheck` con `pg_isready` y `depends_on` con `condition: service_healthy` en `compose.yaml`, manteniendo `5432` solo en la red interna `backend_net`.
- *Que acepté / descarte y por que: Acepte `service_healthy` porque `depends_on` simple solo espera que el contenedor arranque, no que PostgreSQL este listo para aceptar conexiones; descarte publicar `5432` al host porque la API se comunica por `backend_net` y no necesito exponer la base al sistema anfitrion.
- *Prueba propia:
  - *Esperado: `db` pasa a `healthy`, `api` inicia despues y responde en `localhost:8000`, y los datos siguen tras `docker compose down` + `docker compose up -d`.
  - *Observado: `docker compose ps` mostró `db` `(healthy)` y `api` `Up`. Al recrear, una primera consulta con `curl` (alias `Invoke-WebRequest` en PowerShell) cerro la conexión, y al verificar con `Invoke-RestMethod http://localhost:8000/registros` devolvio `id: 1, mensaje: "primer dato de prueba"`.
  - *Conclusion: La red interna y el volumen `pgdata` funcionaron; en PowerShell conviene usar `Invoke-RestMethod` o `curl.exe` en lugar del alias `curl`.

## Decisión 2: Respaldo logico con `pg_dump` y recuperacion con `psql`
- *Consulta / fuente: Exportar la base con `pg_dump` hacia `backups/respaldo.sql` y restaurar con `psql` tras vaciar la tabla.
- *Que acepte / descarte y por que: Acepte `pg_dump` en texto SQL porque es simple de leer y verificar para un TP; descarte depender solo de recrear contenedores porque un borrado de datos dentro de la tabla (`TRUNCATE`) o la perdida del volumen requiere un respaldo externo.
- *Prueba propia:
  - *Esperado: Generar `backups/respaldo.sql`, vaciar `registros` y recuperar la fila original con `psql`.
  - *Observado: `pg_dump` genero el dump con `CREATE TABLE` y la fila `primer dato de prueba`; tras `TRUNCATE`, la consulta quedó vacía, y al restaurar con `psql`, `Invoke-RestMethod http://localhost:8000/registros` volvio a mostrar el registro `1`.
  - *Conclusion: La recuperacion funciona, con el limite de que se pierden cambios posteriores al ultimo `pg_dump`.
