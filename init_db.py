from sqlalchemy import text

from helpers.database import Base, engine
from helpers.logger import logger
import models  # noqa: F401


def init_db():
    try:
        Base.metadata.create_all(bind=engine)
        # Garante colunas adicionais caso a tabela já exista de cargas anteriores
        with engine.begin() as conn:
            conn.execute(
                text(
                    "ALTER TABLE tb_instituicao_encino "
                    "ADD COLUMN IF NOT EXISTS in_acessibilidade BOOLEAN;"
                )
            )
            conn.execute(
                text(
                    "ALTER TABLE tb_instituicao_encino "
                    "ADD COLUMN IF NOT EXISTS in_agua_potavel BOOLEAN;"
                )
            )
        logger.info("Esquema do banco PostgreSQL inicializado/atualizado com sucesso!")
    except Exception as erro:
        logger.exception("Erro ao inicializar o banco de dados: %s", erro)
        raise


if __name__ == "__main__":
    init_db()
