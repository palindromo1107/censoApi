from sqlalchemy import func, or_, select

from helpers.database import session_scope
from models.instituicaoEncino import InstituicaoEnsino
from models.municipio import Municipio


class MunicipioRepository:

    def buscar_por_id_ou_codigo(self, identificador):
        with session_scope() as session:
            stmt = select(Municipio).where(
                or_(
                    Municipio.id == identificador,
                    Municipio.co_municipio == identificador,
                )
            )
            municipio = session.execute(stmt).scalar_one_or_none()
            if municipio:
                session.expunge(municipio)
            return municipio

    def obter_resumo(self, municipio_id):
        with session_scope() as session:
            stmt = select(
                func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(InstituicaoEnsino.qt_mat_bas), 0).label(
                    "qt_matricula"
                ),
            ).where(
                InstituicaoEnsino.id_municipio == municipio_id,
                InstituicaoEnsino.deleted.is_(None),
            )
            row = session.execute(stmt).one()
            return {
                "qt_instituicao_ensino": int(row.qt_instituicao_ensino or 0),
                "qt_matricula": int(row.qt_matricula or 0),
            }
