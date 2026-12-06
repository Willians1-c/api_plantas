from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Login(Base):
    __tablename__ = "Login"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    correo = Column("Correo", String(150), unique=True, nullable=False, index=True)
    password = Column("Contraseña", String(250), nullable=False)
    nombre = Column("Nombre", String(60), nullable=False)
    rol = Column("rol", String(20), nullable=False, default="usuario", server_default="usuario")
    fecha_registro = Column(
        "fecha_registro",
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        server_default=func.current_timestamp(),
    )

    usuario = relationship("Usuario", back_populates="login", uselist=False, cascade="all, delete-orphan")


class Usuario(Base):
    __tablename__ = "Usuario"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"}

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    login_id = Column(Integer, ForeignKey("Login.id", ondelete="CASCADE"), unique=True, nullable=False)
    nombre_usuario = Column(String(60), unique=True, nullable=False, index=True)
    foto_perfil = Column(String(500), nullable=True)
    biografia = Column(String(250), nullable=True)
    token_fcm = Column(Text, nullable=True)

    login = relationship("Login", back_populates="usuario")
    notificaciones = relationship("Notificacion", back_populates="usuario", cascade="all, delete-orphan")
    publicaciones = relationship("Publicacion", back_populates="usuario", cascade="all, delete-orphan")
    comentarios = relationship("Comentario", back_populates="usuario", cascade="all, delete-orphan")
    bitacoras = relationship("Bitacora", back_populates="usuario", cascade="all, delete-orphan")
    favoritos = relationship("Favorito", back_populates="usuario", cascade="all, delete-orphan")
