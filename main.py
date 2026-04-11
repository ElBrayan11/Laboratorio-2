from fastapi import FastAPI
from .api.laboratorios import router as router_laboratorios
from .db import Base, engine
from .models import laboratorios

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Gestión de Laboratorios - Grupo 8",
    description="API para gestionar Personal y Formación del laboratorio ITM",
    version="1.0.0"
)

app.include_router(router_laboratorios)

@app.get("/")
def root():
    return {"Message": "Status OK"}