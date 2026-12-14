from marshmallow import Schema, fields, validate
from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    func,
)
from sqlalchemy.orm import relationship

from helpers.database import Base


class InstituicaoEnsino(Base):
    __tablename__ = "tb_instituicao_encino"

    id = Column(BigInteger, Identity(), primary_key=True)
    co_entidade = Column(BigInteger, nullable=False, unique=True)
    no_entidade = Column(Text, nullable=False)
    id_municipio = Column(BigInteger, ForeignKey("tb_municipio.id"), nullable=True)
    nu_ano_censo = Column(Integer)

    qt_mat_bas = Column(Integer)
    qt_mat_inf = Column(Integer)
    qt_mat_fund = Column(Integer)
    qt_mat_med = Column(Integer)
    qt_mat_prof = Column(Integer)
    qt_mat_eja = Column(Integer)
    qt_mat_esp = Column(Integer)

    # Indicadores de infraestrutura (RF03)
    in_internet = Column(Boolean)
    in_biblioteca = Column(Boolean)
    in_laboratorio_informatica = Column(Boolean)
    in_quadra_esportes = Column(Boolean)
    in_acessibilidade = Column(Boolean)
    in_agua_potavel = Column(Boolean)
    in_esgoto_inexistente = Column(Boolean)
    in_esgoto_rede_publica = Column(Boolean)

    created = Column(DateTime, nullable=False, server_default=func.current_timestamp())
    deleted = Column(DateTime, nullable=True)

    municipio = relationship("Municipio", back_populates="instituicoes")
    cursos = relationship(
        "InstituicaoCurso",
        back_populates="instituicao",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("idx_instituicao_municipio", "id_municipio"),
    )

    @property
    def no_uf(self):
        return self.municipio.uf.no_uf if self.municipio and self.municipio.uf else None

    @property
    def sg_uf(self):
        return self.municipio.uf.sg_uf if self.municipio and self.municipio.uf else None

    @property
    def co_uf(self):
        return self.municipio.uf.co_uf if self.municipio and self.municipio.uf else None

    @property
    def no_municipio(self):
        return self.municipio.no_municipio if self.municipio else None

    @property
    def co_municipio(self):
        return self.municipio.co_municipio if self.municipio else None


class InstituicaoEnsinoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_entidade = fields.Int(required=True)
    no_entidade = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    id_municipio = fields.Int(allow_none=True)

    no_uf = fields.Str(dump_only=True, allow_none=True)
    sg_uf = fields.Str(dump_only=True, allow_none=True)
    co_uf = fields.Int(dump_only=True, allow_none=True)
    no_municipio = fields.Str(dump_only=True, allow_none=True)
    co_municipio = fields.Int(dump_only=True, allow_none=True)

    nu_ano_censo = fields.Int(required=True)
    qt_mat_bas = fields.Int(load_default=0, allow_none=True)
    qt_mat_inf = fields.Int(load_default=0, allow_none=True)
    qt_mat_fund = fields.Int(load_default=0, allow_none=True)
    qt_mat_med = fields.Int(load_default=0, allow_none=True)
    qt_mat_prof = fields.Int(load_default=0, allow_none=True)
    qt_mat_eja = fields.Int(load_default=0, allow_none=True)
    qt_mat_esp = fields.Int(load_default=0, allow_none=True)

    in_internet = fields.Bool(allow_none=True)
    in_biblioteca = fields.Bool(allow_none=True)
    in_laboratorio_informatica = fields.Bool(allow_none=True)
    in_quadra_esportes = fields.Bool(allow_none=True)
    in_acessibilidade = fields.Bool(allow_none=True)
    in_agua_potavel = fields.Bool(allow_none=True)
    in_esgoto_inexistente = fields.Bool(allow_none=True)
    in_esgoto_rede_publica = fields.Bool(allow_none=True)

    created = fields.DateTime(dump_only=True)


class InstituicaoEnsinoCreateSchema(InstituicaoEnsinoSchema):
    co_municipio = fields.Int(required=False, allow_none=True)
    no_municipio = fields.Str(required=False, allow_none=True)
    co_uf = fields.Int(required=False, allow_none=True)
    no_uf = fields.Str(required=False, allow_none=True)
    sg_uf = fields.Str(required=False, allow_none=True)


class InstituicaoEnsinoUpdateSchema(Schema):
    co_entidade = fields.Int()
    no_entidade = fields.Str(validate=validate.Length(min=1, max=255))
    id_municipio = fields.Int(allow_none=True)
    co_municipio = fields.Int(allow_none=True)
    no_municipio = fields.Str(allow_none=True)
    co_uf = fields.Int(allow_none=True)
    no_uf = fields.Str(allow_none=True)
    sg_uf = fields.Str(allow_none=True)
    nu_ano_censo = fields.Int()

    qt_mat_bas = fields.Int(allow_none=True)
    qt_mat_inf = fields.Int(allow_none=True)
    qt_mat_fund = fields.Int(allow_none=True)
    qt_mat_med = fields.Int(allow_none=True)
    qt_mat_prof = fields.Int(allow_none=True)
    qt_mat_eja = fields.Int(allow_none=True)
    qt_mat_esp = fields.Int(allow_none=True)

    in_internet = fields.Bool(allow_none=True)
    in_biblioteca = fields.Bool(allow_none=True)
    in_laboratorio_informatica = fields.Bool(allow_none=True)
    in_quadra_esportes = fields.Bool(allow_none=True)
    in_acessibilidade = fields.Bool(allow_none=True)
    in_agua_potavel = fields.Bool(allow_none=True)
    in_esgoto_inexistente = fields.Bool(allow_none=True)
    in_esgoto_rede_publica = fields.Bool(allow_none=True)
