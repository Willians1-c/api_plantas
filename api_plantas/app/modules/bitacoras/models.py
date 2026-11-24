from datetime import datetime, timezone
from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Bitacora(Base):
    __tablename__ = "Bitacora"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    usuario_id = Column(Integer, ForeignKey("Usuario.id", ondelete="CASCADE"), nullable=False, index=True)
    planta_id = Column(Integer, ForeignKey("Enciclopedia.id"), nullable=False, index=True)
    anotacion = Column(Text, nullable=False)
    fecha_registro = Column(
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.current_timestamp(),
    )

    usuario = relationship("Usuario", back_populates="bitacoras")
    planta = relationship("Enciclopedia")
