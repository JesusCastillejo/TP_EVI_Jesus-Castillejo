# Autoevaluación con rúbrica (V1 y V2)

> Nota: En **V1** registro el estado actual tras construir, probar persistencia/respaldo y preparar la documentación. En **V2** completaré las mejoras luego de la devolución o nuevas pruebas.

| Criterio | V1 (Nivel) | V1 (Evidencia) | V2 (Nivel) | V2 (Mejoras / Evidencia) |
| :--- | :--- | :--- | :--- | :--- |
| **Despliegue reproducible** | Logrado | `app/Dockerfile` fija `python:3.12-slim` y versiones en `requirements.txt`; `compose.yaml` y `README.md` documentan `.env.example` -> `.env` y `docker compose up -d --build`. | *(A completar en V2)* | *(Probar despliegue en otra PC/compañero y anotar comprobación)* |
| **Persistencia y recuperación** | Logrado | Volumen `pgdata` conservó `primer dato de prueba` tras `docker compose down` y `docker compose up -d`; se hizo `pg_dump` en `backups/respaldo.sql` y se restauró con `psql` tras `TRUNCATE`. | *(A completar en V2)* | *(Medir tiempo de recuperación y detallar límites y mejora de respaldo)* |
| **Red y exposición** | Logrado | `docs/arquitectura.md` documenta `backend_net`, publicación `8000:8000` en `api` y `5432` no publicado al host, coincidiendo con `compose.yaml` y `docker compose ps`. | *(A completar en V2)* | *(Ampliar distinción local vs. traslado a otra máquina)* |
| **Seguridad básica** | Logrado | `.env.example` tiene valores ficticios, `.gitignore` excluye `.env`, y `app/Dockerfile` crea y usa `appuser` sin privilegios de `root`. | *(A completar en V2)* | *(Detallar riesgos abiertos y mitigaciones coherentes)* |
| **Evidencias y bitácora** | Logrado | `docs/bitacora.md` reúne 2 decisiones con autoría, fuente, esperado/observado y conclusión de pruebas reales en PowerShell. | *(A completar en V2)* | *(Contrastar alternativas/hipótesis y registrar cambios de V1 a V2)* |
| **Uso documentado de la IA** | Logrado | `docs/bitacora.md` declara el uso de IA como guía y documenta qué se aceptó/descartó y cómo se probó en terminal. | *(A completar en V2)* | *(Sumar contraste crítico de límites/supuestos con pruebas)* |
| **Transferencia y defensa** | En proceso | Proyecto armado y probado en mi PC; falta completar la prueba en otra computadora o con un compañero y la defensa oral. | *(A completar en V2)* | *(Registrar despliegue en otro equipo y ajustes verificados)* |
