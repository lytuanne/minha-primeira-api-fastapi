from fastapi import FastAPI, Body  # type: ignore[reportMissingImports]
from typing import Any, Dict

app = FastAPI()

# Vamos fingir que isso é o nosso banco de dados (uma lista na memória)
banco_de_dados_produtos = [
    {"id": 1, "nome": "Teclado Mecânico", "preco": 250.0},
    {"id": 2, "nome": "Mouse Gamer", "preco": 120.0}
]

# Isso define o tipo de produto como um dicionário de dados
Produto = Dict[str, Any]

# ROTA 1: Buscar todos os produtos (MÉTODO GET)
@app.get("/produtos")
def listar_produtos():
    return banco_de_dados_produtos

# ROTA 2: Adicionar um novo produto (MÉTODO POST)
@app.post("/produtos")
def criar_produto(novo_produto: Produto):
    # Como ele já vem pronto, não precisamos de .dict() nem .model_dump()!
    # Basta salvar direto na nossa lista
    banco_de_dados_produtos.append(novo_produto)
    return {"mensagem": "Produto adicionado com sucesso!", "produto": novo_produto}