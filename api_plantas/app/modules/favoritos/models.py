from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class Favorito(Base):
    __tablename__ = "Favoritos"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    usuario_id = Column("usuario_id", Integer, ForeignKey("Usuario.id", ondelete="CASCADE"), primary_key=True)
    planta_id = Column("planta_id", Integer, ForeignKey("Enciclopedia.id", ondelete="CASCADE"), primary_key=True)

    usuario = relationship("Usuario", back_populates="favoritos")
    planta = relationship("Enciclopedia", back_populates="favoritos")
