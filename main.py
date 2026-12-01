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
def listar_pets():
    sql = "SELECT id, nome, especie, tutorId FROM pets ORDER BY id"
    pets = executar_sql(sql)

    return {
        "dados": [representar_pets(pets) for pets in pets],
        "didatica": {"sql": sql, "parametros": []},
    }

@app.get("/tutores")
def listar_tutores():
    sql = "SELECT id, nome, telefone FROM tutores ORDER BY id"
    tutores = executar_sql(sql)

    return {
        "dados": [representar_tutores(tutores) for tutores in tutores],
        "didatica": {"sql": sql, "parametros": []},
    }