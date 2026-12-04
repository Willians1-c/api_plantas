from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Publicacion(Base):
    __tablename__ = "Publicacion"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    usuario_id = Column("Usuario_id", Integer, ForeignKey("Usuario.id", ondelete="CASCADE"), nullable=False, index=True)
    contenido = Column("Contenido", Text, nullable=False)
    foto_publicacion = Column("Foto_publicacion", String(3000), nullable=True)
    fecha_publicacion = Column(
        "Fecha_publicacion",
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.current_timestamp(),
    )

    usuario = relationship("Usuario", back_populates="publicaciones")
    comentarios = relationship("Comentario", back_populates="publicacion", cascade="all, delete-orphan")


class Comentario(Base):
    __tablename__ = "Comentarios"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    comentario = Column("Comentario", String(500), nullable=False)
    publicacion_id = Column(
        "id_publicacion",
        Integer,
        ForeignKey("Publicacion.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    usuario_id = Column(
        "id_usuario",
        Integer,
        ForeignKey("Usuario.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    fecha_comentario = Column(
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.current_timestamp(),
    )

    publicacion = relationship("Publicacion", back_populates="comentarios")
    usuario = relationship("Usuario", back_populates="comentarios")
