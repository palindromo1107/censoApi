from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from helpers.api import api
from helpers.logger import logger
from models.instituicaoEncino import InstituicaoEnsinoSchema
from services.instituicaoEnsinoService import InstituicaoEnsinoService


instituicaoEnsinoSchema = InstituicaoEnsinoSchema()
instituicoesEnsinoSchema = InstituicaoEnsinoSchema(many=True)
service = InstituicaoEnsinoService()


class InstituicoesControler(Resource):
    def get(self):
        try:
            page = request.args.get("page", default=1, type=int)
            perPage = request.args.get("perPage", default=100, type=int)

            if page < 1 or perPage < 1 or perPage > 500:
                return {"mensagem": "Parâmetros de paginação inválidos"}, 400

            instituicoes = service.get_all(page, perPage)
            return {
                "data": instituicoesEnsinoSchema.dump(instituicoes),
                "pagination": {
                    "page": page,
                    "perPage": perPage,
                    "size": service.count(),
                },
            }, 200
        except SQLAlchemyError:
            logger.exception("Erro ao listar instituições de ensino")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def post(self):
        try:
            dados = request.get_json(silent=True)
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400

            instituicao = service.postData(dados)
            return instituicaoEnsinoSchema.dump(instituicao), 201
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except ValueError as erro:
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            logger.exception("Violação de integridade ao cadastrar instituição")
            return {"mensagem": "Registro duplicado ou violação de integridade"}, 409
        except SQLAlchemyError:
            logger.exception("Erro ao cadastrar instituição de ensino")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


class InstituicaoControler(Resource):
    def get(self, id):
        try:
            instituicao = service.get_by_id(id)
            if instituicao is None:
                return {"mensagem": "Instituição não encontrada"}, 404
            return instituicaoEnsinoSchema.dump(instituicao), 200
        except SQLAlchemyError:
            logger.exception("Erro ao buscar instituição ID=%s", id)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def post(self):
        try:
            dados = request.get_json(silent=True)
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400

            instituicao = service.postData(dados)
            return instituicaoEnsinoSchema.dump(instituicao), 201
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except ValueError as erro:
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            logger.exception("Violação de integridade ao cadastrar instituição")
            return {"mensagem": "Registro duplicado ou violação de integridade"}, 409
        except SQLAlchemyError:
            logger.exception("Erro ao cadastrar instituição de ensino")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def put(self, id):
        try:
            dados = request.get_json(silent=True)
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400

            instituicao = service.putInstituicoesEnsino(id, dados)
            if instituicao is None:
                return {"mensagem": "Instituição não encontrada"}, 404
            return instituicaoEnsinoSchema.dump(instituicao), 200
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except ValueError as erro:
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            logger.exception("Violação de integridade ao atualizar instituição")
            return {"mensagem": "Registro duplicado ou violação de integridade"}, 409
        except SQLAlchemyError:
            logger.exception("Erro ao atualizar instituição ID=%s", id)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def delete(self, id):
        try:
            instituicao = service.deleteInstituicoesEnsino(id)
            if instituicao is None:
                return {"mensagem": "Instituição não encontrada"}, 404
            return {
                "mensagem": "Instituição excluída com sucesso",
                "instituicao": instituicaoEnsinoSchema.dump(instituicao),
            }, 200
        except SQLAlchemyError:
            logger.exception("Erro ao excluir instituição ID=%s", id)
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


class InstituicoesIndicadoresControler(Resource):
    def get(self):
        try:
            co_uf = request.args.get("co_uf", type=int)
            if co_uf is None:
                return {"mensagem": "O parâmetro de consulta 'co_uf' é obrigatório"}, 400

            indicadores = service.get_indicadores_por_uf(co_uf)
            if indicadores is None:
                return {"mensagem": f"Estado (co_uf={co_uf}) não encontrado"}, 404

            return indicadores, 200
        except SQLAlchemyError:
            logger.exception("Erro ao consultar indicadores de infraestrutura")
            return {"mensagem": "Problema ao consultar o banco de dados"}, 500


# Rotas de Instituições de Ensino (RF01 e RF03) mantendo compatibilidade com /v1 e variações
api.add_resource(
    InstituicoesControler,
    "/instituicoesEnsino",
    "/instituicoesEnsino/",
    "/instituicoesensino",
    "/instituicoesensino/",
    "/v1/instituicoesEnsino",
    "/v1/instituicoesEnsino/",
    "/v1/instituicoesensino",
    "/v1/instituicoesensino/",
)
api.add_resource(
    InstituicaoControler,
    "/instituicoesEnsino/<int:id>",
    "/instituicoesensino/<int:id>",
    "/v1/instituicoesEnsino/<int:id>",
    "/v1/instituicoesensino/<int:id>",
)
api.add_resource(
    InstituicoesIndicadoresControler,
    "/instituicoesensino/indicadores",
    "/instituicoesEnsino/indicadores",
    "/v1/instituicoesensino/indicadores",
    "/v1/instituicoesEnsino/indicadores",
)
