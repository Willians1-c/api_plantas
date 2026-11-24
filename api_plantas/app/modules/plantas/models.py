from sqlalchemy import Table, Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

planta_categoria = Table(
    "EnciclopediaCategoria",
    Base.metadata,
    Column("planta_id", Integer, ForeignKey("Enciclopedia.id", ondelete="CASCADE"), primary_key=True),
    Column("categoria_id", Integer, ForeignKey("Categoria.id", ondelete="CASCADE"), primary_key=True),
    mysql_engine="InnoDB",
    mysql_charset="utf8mb4",
)


class Enciclopedia(Base):
    __tablename__ = "Enciclopedia"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nombre_comun = Column("Nombre_comun", String(45), nullable=False, index=True)
    nombre_cientifico = Column("Nombre_cientifico", String(150), unique=True, nullable=False, index=True)
    imagen = Column(String(500), nullable=True)
    habitat = Column(String(45), nullable=True)
    descripcion = Column("Descripcion", Text, nullable=False)
    recomendaciones = Column("Recomendaciones", Text, nullable=True)

    categorias = relationship("Categoria", secondary=planta_categoria, back_populates="plantas")
    favoritos = relationship("Favorito", back_populates="planta", cascade="all, delete-orphan")
