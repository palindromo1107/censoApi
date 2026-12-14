https://github.com/palindromo1107/censoEscolarData.git

API Censo Escolar
│
├── /instituicoesEnsino
│   ├── GET  → Listar instituições
│   ├── POST → Cadastrar instituição
│   │
│   ├── /{id}
│   │   ├── GET    → Consultar instituição
│   │   ├── PUT    → Atualizar instituição
│   │   └── DELETE → Excluir instituição
│   │
│   └── /indicadores
│       └── GET → Consultar indicadores
│
├── /instituicoes/{id_instituicao}/cursos
│   ├── GET → Listar cursos da instituição
│   │
│   └── /{id_curso}
│       └── GET → Consultar detalhes do curso
│
└── /municipios/{id}/resumo
    └── GET → Consultar resumo do município