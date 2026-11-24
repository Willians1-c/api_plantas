from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Categoria(Base):
    __tablename__ = "Categoria"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nombre = Column("Nombre", String(45), unique=True, nullable=False, index=True)
    descripcion = Column("Descripcion", Text, nullable=True)

    plantas = relationship("Enciclopedia", secondary="EnciclopediaCategoria", back_populates="categorias")
