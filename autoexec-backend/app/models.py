from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id             = Column(Integer, primary_key=True, index=True)
    nombre         = Column(String(100), nullable=False)
    email          = Column(String(100), unique=True, nullable=False, index=True)
    password_hash  = Column(String(255), nullable=False)
    tipo_usuario   = Column(String(50), default="candidato")
    activo         = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, server_default=func.now())


class Certificacion(Base):
    __tablename__ = "certificaciones"

    id          = Column(Integer, primary_key=True, index=True)
    nombre      = Column(String(150), nullable=False)
    institucion = Column(String(150), nullable=False)
    anio        = Column(Integer, nullable=False)
    usuario_id  = Column(Integer, nullable=True)