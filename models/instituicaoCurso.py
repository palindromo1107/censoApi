from marshmallow import Schema, fields, validate
from sqlalchemy import (
    BigInteger,
    Column,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import relationship

from helpers.database import Base


class InstituicaoCurso(Base):
    __tablename__ = "tb_instituicao_curso"

    id = Column(BigInteger, Identity(), primary_key=True)
    id_instituicao = Column(
        BigInteger,
        ForeignKey("tb_instituicao_encino.id", ondelete="CASCADE"),
        nullable=False,
    )
    id_area_curso_profissional = Column(Integer, nullable=True)
    no_area_curso_profissional = Column(Text, nullable=True)
    co_curso = Column(BigInteger, nullable=False)
    no_curso = Column(Text, nullable=False)
    qt_curso_tec = Column(Integer, nullable=True)
    qt_mat_curso_tec = Column(Integer, nullable=True)
    nu_ano_censo = Column(Integer, nullable=False, default=2025)
    created = Column(DateTime, nullable=False, server_default=func.current_timestamp())

    instituicao = relationship("InstituicaoEnsino", back_populates="cursos")

    __table_args__ = (
        UniqueConstraint(
            "id_instituicao", "co_curso", "nu_ano_censo",
            name="uq_instituicao_curso_ano",
        ),
        Index("idx_curso_instituicao", "id_instituicao"),
    )


class InstituicaoCursoSchema(Schema):
    id = fields.Int(dump_only=True)
    id_instituicao = fields.Int(dump_only=True)
    id_area_curso_profissional = fields.Int(allow_none=True)
    no_area_curso_profissional = fields.Str(allow_none=True)
    co_curso = fields.Int(required=True)
    no_curso = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    qt_curso_tec = fields.Int(allow_none=True)
    qt_mat_curso_tec = fields.Int(allow_none=True)
    nu_ano_censo = fields.Int(load_default=2025)
    created = fields.DateTime(dump_only=True)


class InstituicaoCursoCreateSchema(InstituicaoCursoSchema):
    pass


class InstituicaoCursoUpdateSchema(Schema):
    id_area_curso_profissional = fields.Int(allow_none=True)
    no_area_curso_profissional = fields.Str(allow_none=True)
    co_curso = fields.Int()
    no_curso = fields.Str(validate=validate.Length(min=1, max=255))
    qt_curso_tec = fields.Int(allow_none=True)
    qt_mat_curso_tec = fields.Int(allow_none=True)
    nu_ano_censo = fields.Int()
