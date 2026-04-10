from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

# ─── PERSONAL ────────────────────────────────────────────────────────────────

class PersonalCreate(BaseModel):
    idCargo:   Optional[int] = None
    nombre:    str = Field(..., max_length=50)
    documento: str = Field(..., max_length=50)
    correo:    str = Field(..., max_length=50)
    telefono:  Optional[str] = Field(None, max_length=50)
    estado:    Optional[bool] = True

class PersonalUpdate(BaseModel):
    idCargo:   Optional[int] = None
    nombre:    Optional[str] = Field(None, max_length=50)
    documento: Optional[str] = Field(None, max_length=50)
    correo:    Optional[str] = Field(None, max_length=50)
    telefono:  Optional[str] = Field(None, max_length=50)
    estado:    Optional[bool] = None

class PersonalOut(BaseModel):
    idPersona: int
    idCargo:   Optional[int]
    nombre:    str
    documento: str
    correo:    str
    telefono:  Optional[str]
    estado:    Optional[bool]

    class Config:
        from_attributes = True


# ─── FORMACION ───────────────────────────────────────────────────────────────

class FormacionCreate(BaseModel):
    idPersona:        int
    nivelDeFormacion: str = Field(..., max_length=50)
    tituloObtenido:   str = Field(..., max_length=100)
    institucion:      str = Field(..., max_length=100)
    fechaFinal:       Optional[date] = None

class FormacionUpdate(BaseModel):
    idPersona:        Optional[int] = None
    nivelDeFormacion: Optional[str] = Field(None, max_length=50)
    tituloObtenido:   Optional[str] = Field(None, max_length=100)
    institucion:      Optional[str] = Field(None, max_length=100)
    fechaFinal:       Optional[date] = None

class FormacionOut(BaseModel):
    idFormacion:      int
    idPersona:        int
    nivelDeFormacion: str
    tituloObtenido:   str
    institucion:      str
    fechaFinal:       Optional[date]

    class Config:
        from_attributes = True