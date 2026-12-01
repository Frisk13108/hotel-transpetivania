import logging

from fastapi import FastAPI, HTTPException, Path, Query, Request, Response
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError

from database import executar_sql

app = FastAPI(title="API de produtos — Projeto Integrador II")


@app.exception_handler(MySQLError)
def erro_de_banco(request: Request, exc: MySQLError):
    logging.getLogger("uvicorn.error").error("Erro no MySQL: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível acessar o banco de dados."},
    )


def representar_pets(pets):
    return {
        "id": pets["id"],
        "nome": pets["nome"],
        "especie": pets["especie"],
        "tutorId": pets["tutorId"],
    }

def representar_tutores(tutores):
    return {
        "id": tutores["id"],
        "nome": tutores["nome"],
        "telefone": tutores["telefone"],
    }


@app.get("/pets")
def listarpets():
    sql = "SELECT id, nome, especie, tutorId FROM pets ORDER BY id"
    pets = executar_sql(sql)

    return {
        "dados": [representar_pets(pets) for pets in pets],
        "didatica": {"sql": sql, "parametros": []},
    }

@app.get("/tutores")
def listartutores():
    sql = "SELECT id, nome, telefone FROM tutores ORDER BY id"
    tutores = executar_sql(sql)

    return {
        "dados": [representar_tutores(tutores) for tutores in tutores],
        "didatica": {"sql": sql, "parametros": []},
    }

@app.get("/tutores")
def consultartutor(
    id: str | None = Query(default=None, min_length=1, max_length=50),
):
    sql = "SELECT id, nome, telefone FROM tutores"
    parametros = ()

    if id is not None:
        sql += " WHERE id = %s"
        parametros = (id,)

    sql += " ORDER BY id"
    tutores = executar_sql(sql, parametros)

    return {
        "dados": [representar_tutores(tutores) for tutores in tutores],
        "didatica": {"sql": sql, "parametros": list(parametros)},
    }

@app.get("/tutores")
def consultarpet(
    id: str | None = Query(default=None, min_length=1, max_length=50),
):
    sql = "SELECT id, nome, especie, tutorId FROM pets"
    parametros = ()

    if id is not None:
        sql += " WHERE id = %s"
        parametros = (id,)

    sql += " ORDER BY id"
    pets = executar_sql(sql, parametros)

    return {
        "dados": [representar_pets(pets) for pets in pets],
        "didatica": {"sql": sql, "parametros": list(parametros)},
    }