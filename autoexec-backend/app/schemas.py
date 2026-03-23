from pydantic import BaseModel, EmailStr
from typing import Optional


# ── Auth ──────────────────────────────────────────────────────────────────────
class UsuarioRegistro(BaseModel):
    nombre:       str
    email:        EmailStr
    password:     str
    tipo_usuario: Optional[str] = "candidato"


class UsuarioLogin(BaseModel):
    email:    EmailStr
    password: str


class TokenRespuesta(BaseModel):
    access_token: str
    token_type:   str = "bearer"
    usuario_id:   int
    nombre:       str
    tipo_usuario: str


# ── Certificaciones ───────────────────────────────────────────────────────────
class CertificacionBase(BaseModel):
    nombre:      str
    institucion: str
    anio:        int


class CertificacionCrear(CertificacionBase):
    pass


class CertificacionRespuesta(CertificacionBase):
    id: int

    class Config:
        from_attributes = True