from datetime import datetime, timezone
from sqlalchemy import Column, Integer, Boolean, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Notificacion(Base):
    __tablename__ = "Notificaciones"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    usuario_id = Column(Integer, ForeignKey("Usuario.id", ondelete="CASCADE"), nullable=False, index=True)
    comentario_id = Column(Integer, ForeignKey("Comentarios.id", ondelete="CASCADE"), nullable=False, index=True)
    leida = Column(Boolean, nullable=False, default=False, server_default="0")
    fecha_notificacion = Column(
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.current_timestamp(),
    )

    usuario = relationship("Usuario", back_populates="notificaciones")
    comentario = relationship("Comentario")
