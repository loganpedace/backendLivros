# API de livros

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from typing import Optional
import secrets
import os

app = FastAPI(
    title="API de Livros",
    description="API para cadastro de livros",
    version="1.0.0",
    contact={
        "name": "Logan Pedace",
        "email": "loganpedace@gmail.com",
    },
)

MEU_USUARIO = "admin"
MINHA_SENHA = "admin"

security = HTTPBasic()

meu_livro = {}

class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

def autenticar_usuario(credentials: HTTPBasicCredentials = Depends(security)):
    username_correct = secrets.compare_digest(credentials.username, MEU_USUARIO)
    password_correct = secrets.compare_digest(credentials.password, MINHA_SENHA)
    if not (username_correct and password_correct):
        raise HTTPException(status_code=401, detail="Credenciais inválidas.")

@app.get("/livros")
def get_livros(page: int = 1, limit: int = 10, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if page < 1 or limit < 1:
        raise HTTPException(status_code=400, detail="Page ou limit inválido. Ambos devem ser maiores que 0.")

    if not meu_livro:
        return {"message": "Nenhum livro cadastrado."}

    start = (page - 1) * limit
    end = start + limit

    livros_paginados = [
        {"id_livro": id_livro, "nome_livro": livro["nome_livro"], "autor_livro": livro["autor_livro"], "ano_livro": livro["ano_livro"]}
        for id_livro, livro in list(meu_livro.items())[start:end]
    ]

    return {
        "page": page,
        "limit": limit,
        "total": len(meu_livro),
        "livros": livros_paginados
    }

@app.post("/adicionar_livro")
def post_livros(id_livro: int, livro: Livro, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if id_livro in meu_livro:
        raise HTTPException(status_code=400, detail="Livro já cadastrado.")
    else:
        meu_livro[id_livro] = livro.model_dump()
        return {"message": "Livro adicionado com sucesso!"}

@app.put("/atualizar_livro/{id_livro}")
def put_livros(id_livro: int, livro: Livro, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    my_book = meu_livro.get(id_livro)
    if not my_book:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        meu_livro[id_livro] = livro.model_dump()
        return {"message": "Livro atualizado com sucesso!"}

@app.delete("/remover_livro/{id_livro}")
def delete_livros(id_livro: int, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if id_livro not in meu_livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        del meu_livro[id_livro]
        return {"message": "Livro removido com sucesso!"}