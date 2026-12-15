import os
import psycopg2
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Registro EVI")


def conectar():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
    )


class RegistroEntrada(BaseModel):
    mensaje: str


@app.on_event("startup")
def crear_tabla():
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS registros (
                    id SERIAL PRIMARY KEY,
                    mensaje TEXT NOT NULL,
                    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                """
            )
        conn.commit()


@app.get("/health")
def health():
    try:
        with conectar() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        return {"estado": "ok"}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/registros")
def crear_registro(item: RegistroEntrada):
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO registros (mensaje) VALUES (%s) RETURNING id, mensaje;",
                (item.mensaje,),
            )
            fila = cur.fetchone()
        conn.commit()
    return {"id": fila[0], "mensaje": fila[1]}


@app.get("/registros")
def listar_registros():
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, mensaje, creado_en FROM registros ORDER BY id;")
            filas = cur.fetchall()
    return [{"id": f[0], "mensaje": f[1], "creado_en": str(f[2])} for f in filas]
