from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models
from src.entities.user import User
from src.exceptions import UserNotFoundError, InvalidPasswordError, PasswordMismatchError
from src.auth.service import verify_password, get_password_hash
import logging


def get_user_by_id(db: Session, user_id: UUID) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        logging.warning(f"User not found with id: {user_id}")
        raise UserNotFoundError(user_id)
    logging.info(f"Successfully retrieved user with user ID: {user_id}")
    return user


def change_password(db: Session, user_id: UUID, form_data: models.PasswordChange) -> None:
    try:
        user = get_user_by_id(db, user_id)
        if not verify_password(form_data.current_password, user.password_hash):
            logging.warning(
                f"Incorrect current password for user ID: {user_id}")
            raise InvalidPasswordError()

        if form_data.new_password != form_data.new_password_confirm:
            logging.warning(
                f"Password mismatch during password change attempt for user user ID: {user_id}")
            raise PasswordMismatchError()

        user.password_hash = get_password_hash(form_data.new_password)
        db.commit()
        logging.info(f"Successfully changed password for user ID: {user_id}")
    except Exception as e:
        logging.warning(f"Error during password change for user ID: {user_id}")
        raise
