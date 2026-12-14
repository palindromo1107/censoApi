from sqlalchemy import select

from helpers.database import session_scope
from models.instituicaoCurso import InstituicaoCurso


class InstituicaoCursoRepository:

    def listar_por_instituicao(self, id_instituicao):
        with session_scope() as session:
            stmt = (
                select(InstituicaoCurso)
                .where(InstituicaoCurso.id_instituicao == id_instituicao)
                .order_by(InstituicaoCurso.no_curso)
            )
            cursos = session.execute(stmt).scalars().all()
            session.expunge_all()
            return cursos

    def buscar_por_id(self, id_instituicao, id_curso):
        with session_scope() as session:
            stmt = select(InstituicaoCurso).where(
                InstituicaoCurso.id == id_curso,
                InstituicaoCurso.id_instituicao == id_instituicao,
            )
            curso = session.execute(stmt).scalar_one_or_none()
            if curso:
                session.expunge(curso)
            return curso

    def buscar_duplicado(self, id_instituicao, co_curso, nu_ano_censo, ignorar_id=None):
        with session_scope() as session:
            stmt = select(InstituicaoCurso).where(
                InstituicaoCurso.id_instituicao == id_instituicao,
                InstituicaoCurso.co_curso == co_curso,
                InstituicaoCurso.nu_ano_censo == nu_ano_censo,
            )
            if ignorar_id is not None:
                stmt = stmt.where(InstituicaoCurso.id != ignorar_id)
            curso = session.execute(stmt).scalar_one_or_none()
            if curso:
                session.expunge(curso)
            return curso

    def cadastrar(self, id_instituicao, data):
        with session_scope() as session:
            curso = InstituicaoCurso(
                id_instituicao=id_instituicao,
                id_area_curso_profissional=data.get("id_area_curso_profissional"),
                no_area_curso_profissional=data.get("no_area_curso_profissional"),
                co_curso=data["co_curso"],
                no_curso=data["no_curso"],
                qt_curso_tec=data.get("qt_curso_tec"),
                qt_mat_curso_tec=data.get("qt_mat_curso_tec"),
                nu_ano_censo=data.get("nu_ano_censo", 2025),
            )
            session.add(curso)
            session.flush()
            novo_id = curso.id

        return self.buscar_por_id(id_instituicao, novo_id)

    def atualizar(self, id_instituicao, id_curso, data):
        with session_scope() as session:
            curso = session.execute(
                select(InstituicaoCurso).where(
                    InstituicaoCurso.id == id_curso,
                    InstituicaoCurso.id_instituicao == id_instituicao,
                )
            ).scalar_one_or_none()

            if curso is None:
                return None

            campos = [
                "id_area_curso_profissional",
                "no_area_curso_profissional",
                "co_curso",
                "no_curso",
                "qt_curso_tec",
                "qt_mat_curso_tec",
                "nu_ano_censo",
            ]
            for campo in campos:
                if campo in data:
                    setattr(curso, campo, data[campo])

            session.flush()

        return self.buscar_por_id(id_instituicao, id_curso)

    def remover(self, id_instituicao, id_curso):
        with session_scope() as session:
            curso = session.execute(
                select(InstituicaoCurso).where(
                    InstituicaoCurso.id == id_curso,
                    InstituicaoCurso.id_instituicao == id_instituicao,
                )
            ).scalar_one_or_none()

            if curso is None:
                return None

            session.expunge(curso)

        with session_scope() as session:
            obj = session.execute(
                select(InstituicaoCurso).where(
                    InstituicaoCurso.id == id_curso,
                    InstituicaoCurso.id_instituicao == id_instituicao,
                )
            ).scalar_one_or_none()
            if obj is not None:
                session.delete(obj)

        return curso
