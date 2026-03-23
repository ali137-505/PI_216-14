from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import Certificacion
from app.schemas import CertificacionCrear, CertificacionRespuesta

router = APIRouter(prefix="/api/certificaciones", tags=["Certificaciones"])


@router.get("", response_model=List[CertificacionRespuesta])
def obtener(db: Session = Depends(get_db)):
    return db.query(Certificacion).all()


@router.post("", response_model=CertificacionRespuesta, status_code=201)
def crear(cert: CertificacionCrear, db: Session = Depends(get_db)):
    nueva = Certificacion(**cert.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@router.put("/{cert_id}", response_model=CertificacionRespuesta)
def actualizar(cert_id: int, cert: CertificacionCrear, db: Session = Depends(get_db)):
    registro = db.query(Certificacion).filter(Certificacion.id == cert_id).first()
    if not registro:
        raise HTTPException(status_code=404, detail="No encontrada")
    for campo, valor in cert.model_dump().items():
        setattr(registro, campo, valor)
    db.commit()
    db.refresh(registro)
    return registro


@router.delete("/{cert_id}")
def eliminar(cert_id: int, db: Session = Depends(get_db)):
    registro = db.query(Certificacion).filter(Certificacion.id == cert_id).first()
    if not registro:
        raise HTTPException(status_code=404, detail="No encontrada")
    db.delete(registro)
    db.commit()
    return {"mensaje": f"Certificación {cert_id} eliminada"}