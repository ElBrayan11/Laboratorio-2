from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..crud.laboratorios import (
    get_all_personal, get_personal_by_id, create_personal, update_personal, delete_personal,
    get_all_formacion, get_formacion_by_id, create_formacion, update_formacion, delete_formacion
)
from ..schemas.laboratorios import PersonalCreate, PersonalUpdate, FormacionCreate, FormacionUpdate

router = APIRouter()

# ─── PERSONAL ────────────────────────────────────────────────────────────────

@router.get("/personal/")
def listar_personal(db: Session = Depends(get_db)):
    return get_all_personal(db)

@router.get("/personal/{id_persona}")
def obtener_personal(id_persona: int, db: Session = Depends(get_db)):
    persona = get_personal_by_id(db, id_persona)
    if persona is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return persona

@router.post("/personal/")
def crear_personal(data: PersonalCreate, db: Session = Depends(get_db)):
    return create_personal(db, data)

@router.put("/personal/{id_persona}")
def actualizar_personal(id_persona: int, data: PersonalUpdate, db: Session = Depends(get_db)):
    persona = update_personal(db, id_persona, data)
    if persona is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return persona

@router.delete("/personal/{id_persona}")
def eliminar_personal(id_persona: int, db: Session = Depends(get_db)):
    persona = delete_personal(db, id_persona)
    if persona is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return persona


# ─── FORMACION ───────────────────────────────────────────────────────────────

@router.get("/formacion/")
def listar_formacion(db: Session = Depends(get_db)):
    return get_all_formacion(db)

@router.get("/formacion/{id_formacion}")
def obtener_formacion(id_formacion: int, db: Session = Depends(get_db)):
    formacion = get_formacion_by_id(db, id_formacion)
    if formacion is None:
        raise HTTPException(status_code=404, detail="Formación no encontrada")
    return formacion

@router.post("/formacion/")
def crear_formacion(data: FormacionCreate, db: Session = Depends(get_db)):
    return create_formacion(db, data)

@router.put("/formacion/{id_formacion}")
def actualizar_formacion(id_formacion: int, data: FormacionUpdate, db: Session = Depends(get_db)):
    formacion = update_formacion(db, id_formacion, data)
    if formacion is None:
        raise HTTPException(status_code=404, detail="Formación no encontrada")
    return formacion

@router.delete("/formacion/{id_formacion}")
def eliminar_formacion(id_formacion: int, db: Session = Depends(get_db)):
    formacion = delete_formacion(db, id_formacion)
    if formacion is None:
        raise HTTPException(status_code=404, detail="Formación no encontrada")
    return formacion