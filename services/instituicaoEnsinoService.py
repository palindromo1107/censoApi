from helpers.logger import logger
from models.instituicaoEncino import (
    InstituicaoEnsinoCreateSchema,
    InstituicaoEnsinoUpdateSchema,
)
from repositories.institucaoEnsinoRepository import InstituicaoEnsinoRepository


class InstituicaoEnsinoService:

    def __init__(self):
        self.repository = InstituicaoEnsinoRepository()
        self.create_schema = InstituicaoEnsinoCreateSchema()
        self.update_schema = InstituicaoEnsinoUpdateSchema()

    def get_all(self, page=1, perPage=100):
        logger.info("Listando instituições de ensino (page=%s, perPage=%s)", page, perPage)
        return self.repository.getInstituicoes(page, perPage)

    def count(self):
        return self.repository.countInstituicoes()

    def get_by_id(self, id):
        logger.info("Buscando instituição de ensino ID=%s", id)
        return self.repository.getInstituicao(id)

    def postData(self, dados):
        logger.info("Validando dados para cadastro de instituição de ensino")
        data = self.create_schema.load(dados)

        existente = self.repository.getByCodigoEntidade(data["co_entidade"])
        if existente is not None:
            raise ValueError(
                f"Já existe uma instituição cadastrada com co_entidade={data['co_entidade']}"
            )

        instituicao = self.repository.postData(data)
        logger.info("Instituição de ensino cadastrada com sucesso (ID=%s)", instituicao.id)
        return instituicao

    def putInstituicoesEnsino(self, id, dados):
        logger.info("Validando dados para atualização da instituição ID=%s", id)
        data = self.update_schema.load(dados)

        if "co_entidade" in data:
            existente = self.repository.getByCodigoEntidade(data["co_entidade"])
            if existente is not None and existente.id != id:
                raise ValueError(
                    f"Já existe outra instituição com co_entidade={data['co_entidade']}"
                )

        instituicao = self.repository.putData(id, data)
        if instituicao is None:
            logger.warning("Instituição ID=%s não encontrada para atualização", id)
            return None

        logger.info("Instituição ID=%s atualizada com sucesso", id)
        return instituicao

    def deleteInstituicoesEnsino(self, id):
        logger.info("Removendo instituição de ensino ID=%s", id)
        instituicao = self.repository.deleteInstituicao(id)

        if instituicao is None:
            logger.warning("Instituição ID=%s não encontrada para remoção", id)
            return None

        logger.info("Instituição ID=%s removida com sucesso", id)
        return instituicao

    def get_indicadores_por_uf(self, co_uf):
        logger.info("Consultando indicadores de infraestrutura para co_uf=%s", co_uf)
        return self.repository.get_indicadores_por_uf(co_uf)
