from fastapi import APIRouter, status
from typing import List
from uuid import UUID
from ..database.core import DbSession
from . import models
from . import service
from src.auth.service import CurrentUser

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.post("/", response_model=models.TodoResponse, status_code=status.HTTP_201_CREATED)
def crete_todo(current_user: CurrentUser, db: DbSession, todo: models.TodoCreateRequest):
    return service.create_todo(current_user, db, todo)


@router.get("/", response_model=List[models.TodoResponse], status_code=status.HTTP_200_OK)
def get_todos(current_user: CurrentUser, db: DbSession) -> List[models.TodoResponse]:
    return service.get_todos(current_user, db)


@router.get("/{todo_id}", response_model=models.TodoResponse)
def get_todo(current_user: CurrentUser, db: DbSession, todo_id: UUID):
    return service.get_todo_by_id(current_user, db, todo_id)


@router.put("/{todo_id}", response_model=models.TodoResponse)
def update_todo(current_user: CurrentUser, db: DbSession, todo_id: UUID, todo: models.TodoCreateRequest):
    return service.update_todo(current_user, db, todo_id, todo)


@router.put("/{todo_id}/complete", response_model=models.TodoResponse)
def complete_todo(current_user: CurrentUser, db: DbSession, todo_id: UUID):
    return service.complete_todo(current_user, db, todo_id)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(current_user: CurrentUser, db: DbSession, todo_id: UUID):
    service.delete_todo(current_user, db, todo_id)
