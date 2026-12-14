from models.uf import Uf
from models.municipio import Municipio
from models.instituicaoEncino import (
    InstituicaoEnsino,
    InstituicaoEnsinoSchema,
    InstituicaoEnsinoCreateSchema,
    InstituicaoEnsinoUpdateSchema,
)
from models.instituicaoCurso import (
    InstituicaoCurso,
    InstituicaoCursoSchema,
    InstituicaoCursoCreateSchema,
    InstituicaoCursoUpdateSchema,
)

__all__ = [
    "Uf",
    "Municipio",
    "InstituicaoEnsino",
    "InstituicaoEnsinoSchema",
    "InstituicaoEnsinoCreateSchema",
    "InstituicaoEnsinoUpdateSchema",
    "InstituicaoCurso",
    "InstituicaoCursoSchema",
    "InstituicaoCursoCreateSchema",
    "InstituicaoCursoUpdateSchema",
]
