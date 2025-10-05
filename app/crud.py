# app/crud.py
from sqlmodel import Session, select
from . import models

def get_todos(db: Session) -> list[models.Todo]:
    return db.exec(select(models.Todo)).all()

def create_todo(db: Session, todo_data: models.Todo) -> models.Todo:
    db.add(todo_data)
    db.commit()
    db.refresh(todo_data)
    return todo_data