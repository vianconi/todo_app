# app/web.py
from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session
from .db import get_db
from .crud import get_todos, create_todo
from .models import Todo

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def get_index(request: Request, db: Session = Depends(get_db)):
    todos = get_todos(db)
    return templates.TemplateResponse("index.html", {"request": request, "todos": todos})

@router.post("/todos", response_class=HTMLResponse)
async def post_todo(
    request: Request,
    db: Session = Depends(get_db),
    title: str = Form(...),
    description: str = Form(...)
):
    new_todo = Todo(title=title, description=description)
    create_todo(db, new_todo)

    # Después de crear, volvemos a obtener todas las tareas y renderizamos SOLO el fragmento de la lista
    todos = get_todos(db)
    return templates.TemplateResponse("_todo_list.html", {"request": request, "todos": todos})