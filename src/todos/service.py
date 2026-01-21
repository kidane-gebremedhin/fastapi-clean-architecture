from datetime import datetime, timezone
from uuid import UUID, uuid4
from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models
from src.auth.models import TokenData
from src.entities.todo import Todo
from src.exceptions import TodoNotFoundError, TodoCreationError
import logging


def create_todo(current_user: TokenData, db: Session, todo: models.TodoCreateRequest) -> Todo:
    try:
        new_todo = Todo(**todo.model_dump())
        new_todo.user_id = current_user.get_uuid()
        db.add(new_todo)
        db.commit()
        db.refresh(new_todo)
        logging.info(
            f"Created a new todo for user ID {current_user.get_uuid()}")
        return new_todo
    except Exception as e:
        logging.error(
            f"Failed to create a todo for user ID {current_user.get_uuid()}")
        raise TodoCreationError(str(e))


def get_todos(current_user: TokenData, db: Session) -> list[models.TodoResponse]:
    todos = db.query(Todo).filter(
        Todo.user_id == current_user.get_uuid()).all()
    logging.info(
        f"Retrived {len(todos)} todos for user ID: {current_user.get_uuid()}")
    return todos


def get_todo_by_id(current_user: TokenData, db: Session, todo_id: UUID) -> models.TodoResponse:
    todo = db.query(Todo).filter(Todo.user_id == current_user.get_uuid()).filter(
        Todo.id == todo_id).first()
    if not todo:
        logging.warning(
            f"Todo {todo_id} not found for user ID: {current_user.get_uuid()}")
        raise TodoNotFoundError(todo_id)

    logging.info(
        f"Retrived todo {todo_id} for user Id: {current_user.get_uuid()}")
    return todo


def update_todo(current_user: TokenData, db: Session, todo_id: UUID, form_data: models.TodoCreateRequest) -> Todo:
    todo = get_todo_by_id(current_user, db, todo_id)
    try:
        todo_data = form_data.model_dump()
        db.query(Todo).filter(Todo.user_id == current_user.get_uuid()).filter(
            Todo.id == todo_id).update(todo_data)
        db.commit()
        db.refresh(todo)
        logging.info(
            f"Successfully updated todo {todo_id} for user ID {current_user.get_uuid()}")
        return todo
    except Exception as e:
        logging.error(
            f"Failed to update todo {todo_id} for user ID: {current_user.get_uuid()} {str(e)}")
        raise TodoCreationError(str(e))


def complete_todo(current_user: TokenData, db: Session, todo_id: UUID) -> Todo:
    todo = get_todo_by_id(current_user, db, todo_id)
    if todo.is_completed:
        logging.warning(
            f"Todo {todo_id} is alredy completed for user ID {current_user.get_uuid()}")
        return todo
    todo.is_completed = True
    todo.completed_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(todo)
    logging.info(
        f"Todo {todo_id} masrked as completed by user ID {current_user.get_uuid()}")
    return todo


def delete_todo(current_user: TokenData, db: Session, todo_id: UUID) -> None:
    todo = get_todo_by_id(current_user, db, todo_id)
    try:
        db.delete(todo)
        db.commit()
        logging.info(
            f"Todo {todo_id} deleted by user ID: {current_user.get_uuid()}")
    except Exception as e:
        logging.error(
            f"Failed to delete a todo {todo_id} for user ID: {current_user.get_uuid()}")
        raise Exception(str(e))
