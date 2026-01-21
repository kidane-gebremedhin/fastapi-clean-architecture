import pytest
from uuid import uuid4
from src.users import service as users_service
from src.auth import service as auth_service
from src.users.models import PasswordChange
from src.exceptions import UserNotFoundError, PasswordMismatchError, InvalidPasswordError
from src.entities.user import User


class TestUsersService:
    def test_get_user_by_id(self, db_session, test_user):
        db_session.add(test_user)
        db_session.commit()
        db_session.refresh(test_user)

        user = users_service.get_user_by_id(db_session, test_user.id)
        assert user is not None
        assert user.id == test_user.id
        assert user.email == test_user.email

        with pytest.raises(UserNotFoundError):
            users_service.get_user_by_id(db_session, uuid4())

    def test_change_password(self, db_session, test_user):
        db_session.add(test_user)
        db_session.commit()
        db_session.refresh(test_user)

        password_change_data = PasswordChange(
            current_password="password123",
            new_password="newpassword123",
            new_password_confirm="newpassword123",
        )

        users_service.change_password(
            db_session, test_user.id, password_change_data)

        updated_user = db_session.query(
            User).filter_by(id=test_user.id).first()
        assert auth_service.verify_password(
            "newpassword123", updated_user.password_hash)

    def test_change_password_invalid_current(self, db_session, test_user):
        db_session.add(test_user)
        db_session.commit()
        db_session.refresh(test_user)

        with pytest.raises(InvalidPasswordError):
            password_change_data = PasswordChange(
                current_password="wrongpassword",
                new_password="newpassword123",
                new_password_confirm="newpassword123"
            )
            users_service.change_password(
                db_session, test_user.id, password_change_data)

    def test_change_password_mismatch(self, db_session, test_user):
        db_session.add(test_user)
        db_session.commit()
        db_session.refresh(test_user)

        with pytest.raises(PasswordMismatchError):
            password_change_data = PasswordChange(
                current_password="password123",
                new_password="newpassword123",
                new_password_confirm="newpassword123_test"
            )
            users_service.change_password(
                db_session, test_user.id, password_change_data)
