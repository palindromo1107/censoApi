from flask_restful import Resource
from psycopg2 import Error as DatabaseError

from helpers.api import api
from helpers.logger import logger
from services.instituicaoEnsinoCursosService import InstituicaoEnsinoCursosService


class InstituicaoEnsinoCursosController(Resource):
    def get(self, id_instituicao):
        try:
            service = InstituicaoEnsinoCursosService()
            cursos = service.listar_cursos(id_instituicao)

            if cursos is None:
                return {"mensagem": "Instituição não encontrada"}, 404

            return {
                "id_instituicao": id_instituicao,
                "nu_ano_censo": 2025,
                "data": cursos,
                "total": len(cursos),
            }, 200
        except DatabaseError:
            logger.exception("Erro ao listar cursos da instituição %s", id_instituicao)
            return {"mensagem": "Problema ao consultar o banco de dados"}, 500


api.add_resource(
    InstituicaoEnsinoCursosController,
    "/instituicoes/<int:id_instituicao>/cursos",
    "/v1/instituicoes/<int:id_instituicao>/cursos",
)
