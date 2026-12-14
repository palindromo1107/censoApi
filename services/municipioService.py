from helpers.logger import logger
from repositories.municipioRepository import MunicipioRepository


class MunicipioService:

    def __init__(self):
        self.repository = MunicipioRepository()

    def obter_resumo_municipio(self, identificador):
        logger.info("Consultando resumo do município identificador=%s", identificador)
        municipio = self.repository.buscar_por_id_ou_codigo(identificador)
        if municipio is None:
            logger.warning("Município identificador=%s não encontrado", identificador)
            return None

        resumo = self.repository.obter_resumo(municipio.id)
        return resumo
