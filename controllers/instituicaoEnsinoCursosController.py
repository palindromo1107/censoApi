from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from helpers.api import api
from helpers.logger import logger
from models.instituicaoCurso import InstituicaoCursoSchema
from services.instituicaoEnsinoCursosService import InstituicaoEnsinoCursosService


curso_schema = InstituicaoCursoSchema()
cursos_schema = InstituicaoCursoSchema(many=True)
service = InstituicaoEnsinoCursosService()


class InstituicaoEnsinoCursosController(Resource):
    def get(self, id_instituicao):
        try:
            cursos = service.listar_cursos(id_instituicao)
            if cursos is None:
                return {"mensagem": "Instituição não encontrada"}, 404

            return {
                "id_instituicao": id_instituicao,
                "data": cursos_schema.dump(cursos),
                "total": len(cursos),
            }, 200
        except SQLAlchemyError:
            logger.exception("Erro ao listar cursos da instituição ID=%s", id_instituicao)
            return {"mensagem": "Problema ao consultar o banco de dados"}, 500

    def post(self, id_instituicao):
        try:
            dados = request.get_json(silent=True)
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400

            curso = service.cadastrar_curso(id_instituicao, dados)
            if curso is None:
                return {"mensagem": "Instituição não encontrada"}, 404

            return curso_schema.dump(curso), 201
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except ValueError as erro:
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            logger.exception("Violação de integridade ao cadastrar curso")
            return {"mensagem": "Curso duplicado ou violação de integridade"}, 409
        except SQLAlchemyError:
            logger.exception("Erro ao cadastrar curso na instituição ID=%s", id_instituicao)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


class InstituicaoEnsinoCursoDetailController(Resource):
    def get(self, id_instituicao, id_curso):
        try:
            curso, erro = service.obter_curso(id_instituicao, id_curso)
            if erro == "INSTITUICAO_NAO_ENCONTRADA":
                return {"mensagem": "Instituição não encontrada"}, 404
            if erro == "CURSO_NAO_ENCONTRADO":
                return {"mensagem": "Curso não encontrado"}, 404

            return curso_schema.dump(curso), 200
        except SQLAlchemyError:
            logger.exception("Erro ao buscar curso ID=%s", id_curso)
            return {"mensagem": "Problema ao consultar o banco de dados"}, 500

    def put(self, id_instituicao, id_curso):
        try:
            dados = request.get_json(silent=True)
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400

            curso, erro = service.atualizar_curso(id_instituicao, id_curso, dados)
            if erro == "INSTITUICAO_NAO_ENCONTRADA":
                return {"mensagem": "Instituição não encontrada"}, 404
            if erro == "CURSO_NAO_ENCONTRADO":
                return {"mensagem": "Curso não encontrado"}, 404

            return curso_schema.dump(curso), 200
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except ValueError as erro:
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            logger.exception("Violação de integridade ao atualizar curso")
            return {"mensagem": "Curso duplicado ou violação de integridade"}, 409
        except SQLAlchemyError:
            logger.exception("Erro ao atualizar curso ID=%s", id_curso)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def delete(self, id_instituicao, id_curso):
        try:
            curso, erro = service.remover_curso(id_instituicao, id_curso)
            if erro == "INSTITUICAO_NAO_ENCONTRADA":
                return {"mensagem": "Instituição não encontrada"}, 404
            if erro == "CURSO_NAO_ENCONTRADO":
                return {"mensagem": "Curso não encontrado"}, 404

            return {
                "mensagem": "Curso removido com sucesso",
                "curso": curso_schema.dump(curso),
            }, 200
        except SQLAlchemyError:
            logger.exception("Erro ao remover curso ID=%s", id_curso)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


# Rotas de Cursos das Instituições de Ensino (RF02)
api.add_resource(
    InstituicaoEnsinoCursosController,
    "/instituicoes/<int:id_instituicao>/cursos",
    "/instituicoes/<int:id_instituicao>/cursos/",
    "/instituicoesensino/<int:id_instituicao>/cursos",
    "/instituicoesEnsino/<int:id_instituicao>/cursos",
    "/v1/instituicoes/<int:id_instituicao>/cursos",
    "/v1/instituicoesensino/<int:id_instituicao>/cursos",
    "/v1/instituicoesEnsino/<int:id_instituicao>/cursos",
)
api.add_resource(
    InstituicaoEnsinoCursoDetailController,
    "/instituicoes/<int:id_instituicao>/cursos/<int:id_curso>",
    "/instituicoesensino/<int:id_instituicao>/cursos/<int:id_curso>",
    "/instituicoesEnsino/<int:id_instituicao>/cursos/<int:id_curso>",
    "/v1/instituicoes/<int:id_instituicao>/cursos/<int:id_curso>",
    "/v1/instituicoesensino/<int:id_instituicao>/cursos/<int:id_curso>",
    "/v1/instituicoesEnsino/<int:id_instituicao>/cursos/<int:id_curso>",
)
