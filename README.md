# censoApi

API Flask com Flask-RESTful e PostgreSQL.

## Configuração

1. Crie um ambiente virtual e instale as dependências:

   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Copie `.env.example` para `.env` e preencha as credenciais do PostgreSQL.
3. Confira se o banco e as tabelas esperadas pelo projeto já existem. O script `init_db.py` pode inicializar o esquema conforme sua implementação.
4. Inicie a API:

   ```bash
   python app.py
   ```

## Rotas principais

As rotas antigas e as rotas com prefixo `/v1` são aceitas:

- `GET /instituicoesEnsino/` ou `GET /v1/instituicoesEnsino/`
- `GET /instituicoesEnsino/<id>` ou `GET /v1/instituicoesEnsino/<id>`
- `POST /instituicoesEnsino` ou `POST /v1/instituicoesEnsino`
- `GET /instituicoes/<id_instituicao>/cursos` ou `GET /v1/instituicoes/<id_instituicao>/cursos`
- `GET /health` ou `GET /v1/health`

A listagem aceita `page` e `perPage`, por exemplo:

`GET /instituicoesEnsino/?page=1&perPage=100`

> O ZIP não inclui `.env`, ambiente virtual, repositório Git ou banco local. Configure suas próprias credenciais antes de executar.
