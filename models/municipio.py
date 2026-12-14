from sqlalchemy import BigInteger, Column, ForeignKey, Identity, Index, Integer, Text
from sqlalchemy.orm import relationship

from helpers.database import Base


class Municipio(Base):
    __tablename__ = "tb_municipio"

    id = Column(BigInteger, Identity(), primary_key=True)
    co_municipio = Column(BigInteger, nullable=False, unique=True)
    no_municipio = Column(Text, nullable=False)
    id_uf = Column(Integer, ForeignKey("tb_uf.id"), nullable=False)

    uf = relationship("Uf", back_populates="municipios")
    instituicoes = relationship("InstituicaoEnsino", back_populates="municipio")

    __table_args__ = (
        Index("idx_municipio_uf", "id_uf"),
    )
