# app/db.py
from sqlmodel import create_engine, Session
from .core.config import settings # Crearemos este archivo pronto

# El connect_args es solo para SQLite. No lo necesitarás para PostgreSQL.
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

def get_db():
    with Session(engine) as session:
        yield session