# 🚀 Minha Primeira API REST com Python & FastAPI

O objetivo principal desse projeto foi compreender os fundamentos do desenvolvimento web, arquitetura de APIs REST, protocolo HTTP e formatos de dados (JSON), além de praticar a configuração de ambiente local com o VS Code e terminal Bash.



## 🛠️ Tecnologias e Ferramentas Utilizadas

* **Python**: Linguagem de programação utilizada para a lógica da API.
* **FastAPI**: Framework para construir APIs.
* **Uvicorn**: Servidor ASGI para rodar a aplicação localmente.
* **VS Code**: Editor de código.
* **Git & GitHub**: Controle de versão e hospedagem do código.



## ⚙️ Conceitos Web Praticados

* **CRUD & Métodos HTTP**: Implementação de rotas de leitura (`GET`) e criação (`POST`) de dados.
* **Endpoints**: Criação das rotas `/produtos` para manipulação de uma lista em memória.
* **JSON**: Formato de comunicação padrão utilizado para transferir dados entre o cliente (navegador) e o servidor.



## 🚀 Como Rodar o Projeto Localmente

### 1. Pré-requisitos
Ter o **Python** instalado.

### 2. Instalar as dependências
Abra o terminal do VS Code (dentro da pasta do projeto) e execute o comando para instalar o FastAPI e o Uvicorn:
```bash
pip install "fastapi[all]"

### 3. Iniciar o Servidor da API
Para ligar a API e colocá-la a escutar requisições, executa o comando:
Bash
python -m uvicorn main:app --reload

### 4. Testar no Navegador (Interface Interativa)
Com o servidor ligado, abrir o navegador de internet e digitaro link fornecido pelo FastAPI:
👉 http://127.0.0.1:8000/docs
Dentro da página (Swagger UI), expanda as barras do GET e do POST, clicar em "Try it out" e depois em "Execute" para testar o envio e a receção de dados em tempo real.


### 📤 Como enviar esta atualização para o GitHub:

Depois de colar o texto acima e salvar o arquivo (`Ctrl + S`), desliga a API no terminal com **`Ctrl + C`** e digita os três comandos para atualizar o repositório:

```bash
git add README.md
git commit -m "Adiciona documentação profissional no README"
git push origin main