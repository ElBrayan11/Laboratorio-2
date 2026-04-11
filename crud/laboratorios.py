from sqlalchemy.orm import Session
from ..models.laboratorios import Personal, Formacion
from ..schemas.laboratorios import PersonalCreate, PersonalUpdate, FormacionCreate, FormacionUpdate

# ─── PERSONAL ────────────────────────────────────────────────────────────────

def get_all_personal(db: Session):
    return db.query(Personal).all()

def get_personal_by_id(db: Session, id_persona: int):
    return db.query(Personal).filter(Personal.idPersona == id_persona).first()

def create_personal(db: Session, data: PersonalCreate):
    nuevo = Personal(
        idCargo=data.idCargo,
        nombre=data.nombre,
        documento=data.documento,
        correo=data.correo,
        telefono=data.telefono,
        estado=data.estado
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def update_personal(db: Session, id_persona: int, data: PersonalUpdate):
    persona = db.query(Personal).filter(Personal.idPersona == id_persona).first()
    if persona is None:
        return None
    persona.idCargo = data.idCargo
    persona.nombre = data.nombre
    persona.documento = data.documento
    persona.correo = data.correo
    persona.telefono = data.telefono
    persona.estado = data.estado
    db.commit()
    db.refresh(persona)
    return persona

def delete_personal(db: Session, id_persona: int):
    persona = db.query(Personal).filter(Personal.idPersona == id_persona).first()
    if persona is None:
        return None
    db.delete(persona)
    db.commit()
    return persona


# ─── FORMACION ───────────────────────────────────────────────────────────────

def get_all_formacion(db: Session):
    return db.query(Formacion).all()

def get_formacion_by_id(db: Session, id_formacion: int):
    return db.query(Formacion).filter(Formacion.idFormacion == id_formacion).first()

def create_formacion(db: Session, data: FormacionCreate):
    nueva = Formacion(
        idPersona=data.idPersona,
        nivelDeFormacion=data.nivelDeFormacion,
        tituloObtenido=data.tituloObtenido,
        institucion=data.institucion,
        fechaFinal=data.fechaFinal
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

def update_formacion(db: Session, id_formacion: int, data: FormacionUpdate):
    formacion = db.query(Formacion).filter(Formacion.idFormacion == id_formacion).first()
    if formacion is None:
        return None
    formacion.idPersona = data.idPersona
    formacion.nivelDeFormacion = data.nivelDeFormacion
    formacion.tituloObtenido = data.tituloObtenido
    formacion.institucion = data.institucion
    formacion.fechaFinal = data.fechaFinal
    db.commit()
    db.refresh(formacion)
    return formacion

def delete_formacion(db: Session, id_formacion: int):
    formacion = db.query(Formacion).filter(Formacion.idFormacion == id_formacion).first()
    if formacion is None:
        return None
    db.delete(formacion)
    db.commit()
    return formacion