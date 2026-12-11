from flask import request
from psycopg2 import Error as DatabaseError
from marshmallow import ValidationError
from flask_restful import Resource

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
        except DatabaseError:
            logger.exception("Erro ao listar instituições")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


class InstituicaoControler(Resource):
    def get(self, id):
        try:
            instituicao = service.get_by_id(id)
            if instituicao is None:
                return {"mensagem": "Instituição não encontrada"}, 404
            return instituicaoEnsinoSchema.dump(instituicao), 200
        except DatabaseError:
            logger.exception("Erro ao buscar instituição")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def post(self):
        try:
            dados = request.get_json()
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400
            instituicao = service.postData(dados)
            return instituicaoEnsinoSchema.dump(instituicao), 201
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except DatabaseError:
            logger.exception("Erro ao cadastrar instituição")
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
        except DatabaseError:
            logger.exception("Erro ao excluir instituição")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500

    def put(self, id):
        try:
            dados = request.get_json()
            if dados is None:
                return {"mensagem": "Dados não enviados"}, 400
            instituicao = service.putInstituicoesEnsino(id, dados)
            if instituicao is None:
                return {"mensagem": "Instituição não encontrada"}, 404
            return instituicaoEnsinoSchema.dump(instituicao), 200
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except DatabaseError:
            logger.exception("Erro ao atualizar instituição")
            return {"mensagem": "Problema ao conectar com o banco de dados"}, 500


# Mantém compatibilidade com URLs antigas e também disponibiliza /v1.
api.add_resource(
    InstituicoesControler,
    "/instituicoesEnsino",
    "/instituicoesEnsino/",
    "/v1/instituicoesEnsino",
    "/v1/instituicoesEnsino/",
)
api.add_resource(
    InstituicaoControler,
    "/instituicoesEnsino/<int:id>",
    "/v1/instituicoesEnsino/<int:id>",
)
