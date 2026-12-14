from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from helpers.api import api
from helpers.logger import logger
from services.municipioService import MunicipioService


service = MunicipioService()


class MunicipioResumoController(Resource):
    def get(self, id):
        try:
            resumo = service.obter_resumo_municipio(id)
            if resumo is None:
                return {"mensagem": "Município não encontrado"}, 404

            return resumo, 200
        except SQLAlchemyError:
            logger.exception("Erro ao consultar resumo do município ID=%s", id)
            return {"mensagem": "Problema ao consultar o banco de dados"}, 500


# Rota de resumo por município (RF04)
api.add_resource(
    MunicipioResumoController,
    "/municipios/<int:id>/resumo",
    "/v1/municipios/<int:id>/resumo",
)
