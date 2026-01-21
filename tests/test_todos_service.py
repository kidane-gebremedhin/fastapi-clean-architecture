import pytest
from uuid import uuid4
from src.entities.todo import Todo
from src.todos import service as todos_service
from src.exceptions import TodoNotFoundError
from src.todos.models import TodoCreateRequest
from typing import List


class TestTodosService:
    def test_create_todo(self, db_session, test_token_data):
        todo_data = TodoCreateRequest(
            description="New Description"
        )
        new_todo = todos_service.create_todo(
            test_token_data, db_session, todo_data)
        assert new_todo is not None
        assert new_todo.description == "New Description"
        assert new_todo.user_id == test_token_data.get_uuid()
        assert not new_todo.is_completed

    def test_get_todos(self, db_session, test_token_data, test_todo):
        test_todo.user_id = test_token_data.get_uuid()
        db_session.add(test_todo)
        db_session.commit()
        db_session.refresh(test_todo)

        todos: List[Todo] = todos_service.get_todos(
            test_token_data, db_session)
        assert len(todos) == 1
        assert todos[0].id == test_todo.id
        assert todos[0].user_id == test_token_data.get_uuid()

    def test_get_todo_by_id(self, db_session, test_token_data, test_todo):
        test_todo.user_id = test_token_data.get_uuid()
        db_session.add(test_todo)
        db_session.commit()
        db_session.refresh(test_todo)

        todo = todos_service.get_todo_by_id(
            test_token_data, db_session, test_todo.id)
        assert todo is not None
        assert todo.id == test_todo.id
        assert todo.user_id == test_token_data.get_uuid()

        with pytest.raises(TodoNotFoundError):
            todos_service.get_todo_by_id(test_token_data, db_session, uuid4())

    def test_complete_todo(self, db_session, test_token_data, test_todo):
        test_todo.user_id = test_token_data.get_uuid()
        db_session.add(test_todo)
        db_session.commit()
        db_session.refresh(test_todo)

        completed_todo: Todo = todos_service.complete_todo(
            test_token_data, db_session, test_todo.id)
        assert completed_todo is not None
        assert completed_todo.id == test_todo.id
        assert completed_todo.user_id == test_token_data.get_uuid()
        assert completed_todo.is_completed
        assert completed_todo.completed_at is not None

    def test_delete_todo(self, db_session, test_token_data, test_todo):
        test_todo.user_id = test_token_data.get_uuid()
        db_session.add(test_todo)
        db_session.commit()
        db_session.refresh(test_todo)

        todo = db_session.query(Todo).filter_by(id=test_todo.id).first()
        assert todo is not None

        todos_service.delete_todo(test_token_data, db_session, test_todo.id)
        todo = db_session.query(Todo).filter_by(id=test_todo.id).first()
        assert todo is None
