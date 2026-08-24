# API de livros

from fastapi import FastAPI, HTTPException

app = FastAPI()

meu_livro = {}

@app.get("/livros")
def get_livros():
    if not meu_livro:
        return {"message": "Não existe nenhum livro cadastrado."}
    else:
        return {"livros": meu_livro}

@app.post("/adicionar_livro")
def post_livros(id_livro: int, nome_livro: str, autor_livro: str, ano_livro: int):
    if id_livro in meu_livro:
        raise HTTPException(status_code=400, detail="Livro já cadastrado.")
    else:
        meu_livro[id_livro] = {
            "nome_livro": nome_livro,
            "autor_livro": autor_livro,
            "ano_livro": ano_livro
        }
        return {"message": "Livro adicionado com sucesso!"}

@app.put("/atualizar_livro/{id_livro}")
def put_livros(id_livro: int, nome_livro: str, autor_livro: str, ano_livro: int):
    my_book = meu_livro.get(id_livro)
    if not my_book:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        if nome_livro:
            my_book["nome_livro"] = nome_livro
        if autor_livro:
            my_book["autor_livro"] = autor_livro
        if ano_livro:
            my_book["ano_livro"] = ano_livro

        return {"message": "Livro atualizado com sucesso!"}

@app.delete("/remover_livro/{id_livro}")
def delete_livros(id_livro: int):
    if id_livro not in meu_livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        del meu_livro[id_livro]
        return {"message": "Livro removido com sucesso!"}