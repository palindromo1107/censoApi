from helpers.logger import logger
from models.instituicaoCurso import (
    InstituicaoCursoCreateSchema,
    InstituicaoCursoUpdateSchema,
)
from repositories.institucaoEnsinoRepository import InstituicaoEnsinoRepository
from repositories.instituicaoCursoRepository import InstituicaoCursoRepository


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.instituicao_repository = InstituicaoEnsinoRepository()
        self.curso_repository = InstituicaoCursoRepository()
        self.create_schema = InstituicaoCursoCreateSchema()
        self.update_schema = InstituicaoCursoUpdateSchema()

    def listar_cursos(self, id_instituicao):
        logger.info("Listando cursos da instituição ID=%s", id_instituicao)
        if not self.instituicao_repository.instituicao_existe(id_instituicao):
            logger.warning("Instituição ID=%s não encontrada", id_instituicao)
            return None

        return self.curso_repository.listar_por_instituicao(id_instituicao)

    def obter_curso(self, id_instituicao, id_curso):
        logger.info("Buscando curso ID=%s da instituição ID=%s", id_curso, id_instituicao)
        if not self.instituicao_repository.instituicao_existe(id_instituicao):
            return None, "INSTITUICAO_NAO_ENCONTRADA"

        curso = self.curso_repository.buscar_por_id(id_instituicao, id_curso)
        if curso is None:
            return None, "CURSO_NAO_ENCONTRADO"

        return curso, None

    def cadastrar_curso(self, id_instituicao, dados):
        logger.info("Cadastrando curso na instituição ID=%s", id_instituicao)
        if not self.instituicao_repository.instituicao_existe(id_instituicao):
            return None

        data = self.create_schema.load(dados)
        nu_ano_censo = data.get("nu_ano_censo", 2025)

        duplicado = self.curso_repository.buscar_duplicado(
            id_instituicao, data["co_curso"], nu_ano_censo
        )
        if duplicado is not None:
            raise ValueError(
                f"Curso co_curso={data['co_curso']} já cadastrado nesta instituição para o ano {nu_ano_censo}"
            )

        curso = self.curso_repository.cadastrar(id_instituicao, data)
        logger.info("Curso ID=%s cadastrado com sucesso na instituição ID=%s", curso.id, id_instituicao)
        return curso

    def atualizar_curso(self, id_instituicao, id_curso, dados):
        logger.info("Atualizando curso ID=%s da instituição ID=%s", id_curso, id_instituicao)
        if not self.instituicao_repository.instituicao_existe(id_instituicao):
            return None, "INSTITUICAO_NAO_ENCONTRADA"

        atual = self.curso_repository.buscar_por_id(id_instituicao, id_curso)
        if atual is None:
            return None, "CURSO_NAO_ENCONTRADO"

        data = self.update_schema.load(dados)
        co_curso = data.get("co_curso", atual.co_curso)
        nu_ano_censo = data.get("nu_ano_censo", atual.nu_ano_censo)

        duplicado = self.curso_repository.buscar_duplicado(
            id_instituicao, co_curso, nu_ano_censo, ignorar_id=id_curso
        )
        if duplicado is not None:
            raise ValueError(
                f"Já existe outro registro do curso co_curso={co_curso} para o ano {nu_ano_censo}"
            )

        curso = self.curso_repository.atualizar(id_instituicao, id_curso, data)
        logger.info("Curso ID=%s atualizado com sucesso", id_curso)
        return curso, None

    def remover_curso(self, id_instituicao, id_curso):
        logger.info("Removendo curso ID=%s da instituição ID=%s", id_curso, id_instituicao)
        if not self.instituicao_repository.instituicao_existe(id_instituicao):
            return None, "INSTITUICAO_NAO_ENCONTRADA"

        curso = self.curso_repository.remover(id_instituicao, id_curso)
        if curso is None:
            return None, "CURSO_NAO_ENCONTRADO"

        logger.info("Curso ID=%s removido com sucesso", id_curso)
        return curso, None
