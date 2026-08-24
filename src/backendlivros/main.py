# API de livros

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

meu_livro = {}

class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

@app.get("/livros")
def get_livros():
    if not meu_livro:
        return {"message": "Não existe nenhum livro cadastrado."}
    else:
        return {"livros": meu_livro}

@app.post("/adicionar_livro")
def post_livros(id_livro: int, livro: Livro):
    if id_livro in meu_livro:
        raise HTTPException(status_code=400, detail="Livro já cadastrado.")
    else:
        meu_livro[id_livro] = {
            livro.model_dump()
        }
        return {"message": "Livro adicionado com sucesso!"}

@app.put("/atualizar_livro/{id_livro}")
def put_livros(id_livro: int, livro: Livro):
    my_book = meu_livro.get(id_livro)
    if not my_book:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        my_book[id_livro] = livro.model_dump()

        return {"message": "Livro atualizado com sucesso!"}

@app.delete("/remover_livro/{id_livro}")
def delete_livros(id_livro: int):
    if id_livro not in meu_livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        del meu_livro[id_livro]
        return {"message": "Livro removido com sucesso!"}