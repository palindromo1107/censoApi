from datetime import datetime
from sqlalchemy import case, func, select
from sqlalchemy.orm import joinedload

from helpers.database import session_scope
from models.instituicaoCurso import InstituicaoCurso
from models.instituicaoEncino import InstituicaoEnsino
from models.municipio import Municipio
from models.uf import Uf


class InstituicaoEnsinoRepository:

    def _resolver_municipio(self, session, data):
        if data.get("id_municipio"):
            return data["id_municipio"]

        co_municipio = data.get("co_municipio")
        if not co_municipio:
            return None

        municipio = session.execute(
            select(Municipio).where(Municipio.co_municipio == co_municipio)
        ).scalar_one_or_none()

        if municipio:
            return municipio.id

        co_uf = data.get("co_uf")
        if not co_uf:
            return None

        uf = session.execute(
            select(Uf).where(Uf.co_uf == co_uf)
        ).scalar_one_or_none()

        if not uf:
            uf = Uf(
                co_uf=co_uf,
                no_uf=data.get("no_uf") or f"UF {co_uf}",
                sg_uf=data.get("sg_uf"),
            )
            session.add(uf)
            session.flush()

        municipio = Municipio(
            co_municipio=co_municipio,
            no_municipio=data.get("no_municipio") or f"Município {co_municipio}",
            id_uf=uf.id,
        )
        session.add(municipio)
        session.flush()
        return municipio.id

    def getInstituicoes(self, page=1, perPage=100):
        offset = (page - 1) * perPage
        with session_scope() as session:
            stmt = (
                select(InstituicaoEnsino)
                .options(
                    joinedload(InstituicaoEnsino.municipio).joinedload(Municipio.uf)
                )
                .where(InstituicaoEnsino.deleted.is_(None))
                .order_by(InstituicaoEnsino.id)
                .limit(perPage)
                .offset(offset)
            )
            instituicoes = session.execute(stmt).scalars().unique().all()
            session.expunge_all()
            return instituicoes

    def countInstituicoes(self):
        with session_scope() as session:
            stmt = select(func.count(InstituicaoEnsino.id)).where(
                InstituicaoEnsino.deleted.is_(None)
            )
            return session.execute(stmt).scalar_one()

    def getInstituicao(self, id):
        with session_scope() as session:
            stmt = (
                select(InstituicaoEnsino)
                .options(
                    joinedload(InstituicaoEnsino.municipio).joinedload(Municipio.uf)
                )
                .where(
                    InstituicaoEnsino.id == id,
                    InstituicaoEnsino.deleted.is_(None),
                )
            )
            instituicao = session.execute(stmt).scalar_one_or_none()
            if instituicao:
                session.expunge_all()
            return instituicao

    def getByCodigoEntidade(self, co_entidade):
        with session_scope() as session:
            stmt = select(InstituicaoEnsino).where(
                InstituicaoEnsino.co_entidade == co_entidade
            )
            instituicao = session.execute(stmt).scalar_one_or_none()
            if instituicao:
                session.expunge(instituicao)
            return instituicao

    def postData(self, data):
        with session_scope() as session:
            id_municipio = self._resolver_municipio(session, data)

            nova_instituicao = InstituicaoEnsino(
                co_entidade=data["co_entidade"],
                no_entidade=data["no_entidade"],
                id_municipio=id_municipio,
                nu_ano_censo=data["nu_ano_censo"],
                qt_mat_bas=data.get("qt_mat_bas"),
                qt_mat_inf=data.get("qt_mat_inf"),
                qt_mat_fund=data.get("qt_mat_fund"),
                qt_mat_med=data.get("qt_mat_med"),
                qt_mat_prof=data.get("qt_mat_prof"),
                qt_mat_eja=data.get("qt_mat_eja"),
                qt_mat_esp=data.get("qt_mat_esp"),
                in_internet=data.get("in_internet"),
                in_biblioteca=data.get("in_biblioteca"),
                in_laboratorio_informatica=data.get("in_laboratorio_informatica"),
                in_quadra_esportes=data.get("in_quadra_esportes"),
                in_acessibilidade=data.get("in_acessibilidade"),
                in_agua_potavel=data.get("in_agua_potavel"),
                in_esgoto_inexistente=data.get("in_esgoto_inexistente"),
                in_esgoto_rede_publica=data.get("in_esgoto_rede_publica"),
            )
            session.add(nova_instituicao)
            session.flush()
            novo_id = nova_instituicao.id

        return self.getInstituicao(novo_id)

    def putData(self, id, data):
        with session_scope() as session:
            instituicao = session.execute(
                select(InstituicaoEnsino).where(
                    InstituicaoEnsino.id == id,
                    InstituicaoEnsino.deleted.is_(None),
                )
            ).scalar_one_or_none()

            if instituicao is None:
                return None

            if any(k in data for k in ("id_municipio", "co_municipio")):
                instituicao.id_municipio = self._resolver_municipio(session, data)

            campos_atualizaveis = [
                "co_entidade",
                "no_entidade",
                "nu_ano_censo",
                "qt_mat_bas",
                "qt_mat_inf",
                "qt_mat_fund",
                "qt_mat_med",
                "qt_mat_prof",
                "qt_mat_eja",
                "qt_mat_esp",
                "in_internet",
                "in_biblioteca",
                "in_laboratorio_informatica",
                "in_quadra_esportes",
                "in_acessibilidade",
                "in_agua_potavel",
                "in_esgoto_inexistente",
                "in_esgoto_rede_publica",
            ]
            for campo in campos_atualizaveis:
                if campo in data:
                    setattr(instituicao, campo, data[campo])

            session.flush()

        return self.getInstituicao(id)

    def deleteInstituicao(self, id):
        with session_scope() as session:
            stmt = (
                select(InstituicaoEnsino)
                .options(
                    joinedload(InstituicaoEnsino.municipio).joinedload(Municipio.uf)
                )
                .where(
                    InstituicaoEnsino.id == id,
                    InstituicaoEnsino.deleted.is_(None),
                )
            )
            instituicao = session.execute(stmt).scalar_one_or_none()

            if instituicao is None:
                return None

            instituicao.deleted = datetime.utcnow()
            session.flush()
            session.expunge_all()
            return instituicao

    def instituicao_existe(self, id_instituicao):
        with session_scope() as session:
            stmt = select(InstituicaoEnsino.id).where(
                InstituicaoEnsino.id == id_instituicao,
                InstituicaoEnsino.deleted.is_(None),
            )
            return session.execute(stmt).scalar_one_or_none() is not None

    # RF03: Indicadores de infraestrutura das Instituições de Ensino por Estado (co_uf)
    def get_indicadores_por_uf(self, co_uf):
        with session_scope() as session:
            uf = session.execute(
                select(Uf).where(Uf.co_uf == co_uf)
            ).scalar_one_or_none()

            if uf is None:
                return None

            stmt = (
                select(
                    func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                    func.coalesce(
                        func.sum(case((InstituicaoEnsino.in_internet.is_(True), 1), else_=0)),
                        0,
                    ).label("qt_internet"),
                    func.coalesce(
                        func.sum(case((InstituicaoEnsino.in_biblioteca.is_(True), 1), else_=0)),
                        0,
                    ).label("qt_biblioteca"),
                    func.coalesce(
                        func.sum(
                            case(
                                (InstituicaoEnsino.in_laboratorio_informatica.is_(True), 1),
                                else_=0,
                            )
                        ),
                        0,
                    ).label("qt_lab_informatica"),
                    func.coalesce(
                        func.sum(
                            case((InstituicaoEnsino.in_quadra_esportes.is_(True), 1), else_=0)
                        ),
                        0,
                    ).label("qt_quadra"),
                    func.coalesce(
                        func.sum(
                            case((InstituicaoEnsino.in_acessibilidade.is_(True), 1), else_=0)
                        ),
                        0,
                    ).label("qt_acessibilidade"),
                    func.coalesce(
                        func.sum(
                            case((InstituicaoEnsino.in_agua_potavel.is_(True), 1), else_=0)
                        ),
                        0,
                    ).label("qt_agua_potavel"),
                    func.coalesce(
                        func.sum(
                            case(
                                (InstituicaoEnsino.in_esgoto_rede_publica.is_(True), 1),
                                else_=0,
                            )
                        ),
                        0,
                    ).label("qt_esgoto_rede_publica"),
                    func.coalesce(
                        func.sum(
                            case(
                                (InstituicaoEnsino.in_esgoto_inexistente.is_(True), 1),
                                else_=0,
                            )
                        ),
                        0,
                    ).label("qt_esgoto_inexistente"),
                )
                .select_from(InstituicaoEnsino)
                .join(Municipio, InstituicaoEnsino.id_municipio == Municipio.id)
                .join(Uf, Municipio.id_uf == Uf.id)
                .where(
                    Uf.co_uf == co_uf,
                    InstituicaoEnsino.deleted.is_(None),
                )
            )

            row = session.execute(stmt).one()
            return {
                "co_uf": uf.co_uf,
                "no_uf": uf.no_uf,
                "sg_uf": uf.sg_uf,
                "qt_instituicao_ensino": int(row.qt_instituicao_ensino or 0),
                "qt_internet": int(row.qt_internet or 0),
                "qt_biblioteca": int(row.qt_biblioteca or 0),
                "qt_lab_informatica": int(row.qt_lab_informatica or 0),
                "qt_quadra": int(row.qt_quadra or 0),
                "qt_acessibilidade": int(row.qt_acessibilidade or 0),
                "qt_agua_potavel": int(row.qt_agua_potavel or 0),
                "qt_esgoto": int(row.qt_esgoto_rede_publica or 0),
                "qt_esgoto_rede_publica": int(row.qt_esgoto_rede_publica or 0),
                "qt_esgoto_inexistente": int(row.qt_esgoto_inexistente or 0),
            }

    # --- Métodos de Cursos mantidos também neste repositório para compatibilidade ---
    def listar_cursos_por_instituicao(self, id_instituicao):
        with session_scope() as session:
            stmt = (
                select(InstituicaoCurso)
                .where(InstituicaoCurso.id_instituicao == id_instituicao)
                .order_by(InstituicaoCurso.no_curso)
            )
            cursos = session.execute(stmt).scalars().all()
            session.expunge_all()
            return cursos
