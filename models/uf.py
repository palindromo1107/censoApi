from sqlalchemy import Column, Identity, Integer, Text
from sqlalchemy.orm import relationship

from helpers.database import Base


class Uf(Base):
    __tablename__ = "tb_uf"

    id = Column(Integer, Identity(), primary_key=True)
    co_uf = Column(Integer, nullable=False, unique=True)
    no_uf = Column(Text, nullable=False)
    sg_uf = Column(Text)

    municipios = relationship("Municipio", back_populates="uf")
