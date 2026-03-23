from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from jose import jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
import os

from app.database import get_db
from app.models import Usuario
from app.schemas import UsuarioRegistro, UsuarioLogin, TokenRespuesta

router = APIRouter(prefix="/auth", tags=["Autenticación"])

SECRET_KEY      = os.getenv("SECRET_KEY", "clave_secreta_cambiar_en_produccion")
ALGORITHM       = "HS256"
EXPIRACION_MINS = 60 * 24

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)


def hash_password(password: str) -> str:
    return pwd_context.hash(password[:72])


def verificar_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password[:72], hashed)


def crear_token(data: dict) -> str:
    payload = data.copy()
    expira  = datetime.utcnow() + timedelta(minutes=EXPIRACION_MINS)
    payload.update({"exp": expira})
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


@router.post("/register", response_model=TokenRespuesta, status_code=201)
def register(datos: UsuarioRegistro, db: Session = Depends(get_db)):
    existe = db.query(Usuario).filter(Usuario.email == datos.email).first()
    if existe:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El correo ya está registrado"
        )

    nuevo = Usuario(
        nombre        = datos.nombre,
        email         = datos.email,
        password_hash = hash_password(datos.password),
        tipo_usuario  = datos.tipo_usuario
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)

    token = crear_token({"sub": str(nuevo.id), "email": nuevo.email})
    return TokenRespuesta(
        access_token = token,
        usuario_id   = nuevo.id,
        nombre       = nuevo.nombre,
        tipo_usuario = nuevo.tipo_usuario
    )


@router.post("/login", response_model=TokenRespuesta)
def login(datos: UsuarioLogin, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.email == datos.email).first()

    if not usuario or not verificar_password(datos.password, usuario.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos"
        )

    token = crear_token({"sub": str(usuario.id), "email": usuario.email})
    return TokenRespuesta(
        access_token = token,
        usuario_id   = usuario.id,
        nombre       = usuario.nombre,
        tipo_usuario = usuario.tipo_usuario
    )