# app/main.py
from fastapi import FastAPI
from sqlmodel import SQLModel
from .db import engine
from .web import router as web_router

# Función para crear las tablas al iniciar (simple, para el proyecto real usarás Alembic)
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(web_router)