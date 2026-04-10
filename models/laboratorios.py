from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from Trabajo2.db import Base

class Personal(Base):
    __tablename__ = "personal"
    __table_args__ = {"schema": "grupo_8"}

    idPersona  = Column(Integer, primary_key=True, index=True, autoincrement=True)
    idCargo    = Column(Integer, nullable=True)
    nombre     = Column(String(50), nullable=False)
    documento  = Column(String(50), nullable=False)
    correo     = Column(String(50), nullable=False)
    telefono   = Column(String(50), nullable=True)
    estado     = Column(Boolean, default=True)


class Formacion(Base):
    __tablename__ = "formacion"
    __table_args__ = {"schema": "grupo_8"}

    idFormacion      = Column(Integer, primary_key=True, index=True, autoincrement=True)
    idPersona        = Column(Integer, ForeignKey("grupo_8.personal.idPersona"), nullable=False)
    nivelDeFormacion = Column(String(50), nullable=False)
    tituloObtenido   = Column(String(100), nullable=False)
    institucion      = Column(String(100), nullable=False)
    fechaFinal       = Column(Date, nullable=True)