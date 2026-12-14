# censoApi (SQLAlchemy + Flask-RESTful + PostgreSQL)

API REST para disponibilizar e gerenciar os dados do **Censo Escolar 2025**, construída com **Flask**, **Flask-RESTful**, **SQLAlchemy 2.0**, **Logging** e **PostgreSQL**, seguindo a arquitetura em camadas (**Controller**, **Service** e **Repository**).

## Estrutura do Projeto

```text
censoApi/
├── app.py
├── init_db.py
├── schema.sql
├── requirements.txt
├── .env
├── .env.example
├── controllers/
│   ├── indexControler.py
│   ├── instituicaoEnsinoControler.py
│   ├── instituicaoEnsinoCursosController.py
│   └── municipioController.py
├── services/
│   ├── instituicaoEnsinoService.py
│   ├── instituicaoEnsinoCursosService.py
│   └── municipioService.py
├── repositories/
│   ├── institucaoEnsinoRepository.py
│   ├── instituicaoCursoRepository.py
│   └── municipioRepository.py
├── models/
│   ├── uf.py
│   ├── municipio.py
│   ├── instituicaoEncino.py
│   └── instituicaoCurso.py
└── helpers/
    ├── api/
    ├── application/
    ├── database/
    ├── environment/
    └── logger/
```

## Configuração e Execução

1. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Ajuste as variáveis de conexão com o PostgreSQL no arquivo `.env` e inicialize/atualize o esquema:
   ```bash
   python init_db.py
   ```

4. Inicie a API:
   ```bash
   python app.py
   ```

## Endpoints Disponíveis

### RF01 — Instituições de Ensino
- `GET /instituicoesEnsino?page=1&perPage=100` — Lista instituições paginadas
- `GET /instituicoesEnsino/<id>` — Detalha uma instituição por ID
- `POST /instituicoesEnsino` — Cadastra uma nova instituição
- `PUT /instituicoesEnsino/<id>` — Atualiza uma instituição existente
- `DELETE /instituicoesEnsino/<id>` — Remove (soft delete) uma instituição

### RF02 — Cursos das Instituições de Ensino
- `GET /instituicoes/<id_instituicao>/cursos` — Lista cursos da instituição
- `GET /instituicoes/<id_instituicao>/cursos/<id_curso>` — Detalha um curso
- `POST /instituicoes/<id_instituicao>/cursos` — Cadastra um curso na instituição
- `PUT /instituicoes/<id_instituicao>/cursos/<id_curso>` — Atualiza um curso
- `DELETE /instituicoes/<id_instituicao>/cursos/<id_curso>` — Remove um curso

### RF03 — Indicadores de Infraestrutura por Estado
- `GET /instituicoesensino/indicadores?co_uf=25`
  ```json
  {
    "co_uf": 25,
    "no_uf": "Paraíba",
    "sg_uf": "PB",
    "qt_instituicao_ensino": 100,
    "qt_internet": 80,
    "qt_biblioteca": 40,
    "qt_lab_informatica": 7,
    "qt_quadra": 25,
    "qt_acessibilidade": 50,
    "qt_agua_potavel": 95,
    "qt_esgoto": 60,
    "qt_esgoto_rede_publica": 60,
    "qt_esgoto_inexistente": 5
  }
  ```

### RF04 — Resumo por Município
- `GET /municipios/<id>/resumo`
  ```json
  {
    "qt_instituicao_ensino": 300,
    "qt_matricula": 5000
  }
  ```
