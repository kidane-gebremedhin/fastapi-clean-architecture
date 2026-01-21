from datetime import timedelta, datetime, timezone
from typing import Annotated
from uuid import UUID, uuid4
from fastapi import Depends
from passlib.context import CryptContext
import jwt
from jwt import PyJWTError
from sqlalchemy.orm import Session
from src.entities.user import User
from . import models
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from ..exceptions import AuthenticationError
import logging
import os

ACCESS_TOKEN_SECRET_KEY = os.getenv("ACCESS_TOKEN_SECRET_KEY")
ACCESS_TOKEN_ALGORITHM = os.getenv("ACCESS_TOKEN_ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = float(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return bcrypt_context.hash(password)


def authenticate_user(email: str, password: str, db: Session) -> User | bool:
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password_hash):
        logging.warning(f"Failed authentication attempt from email: {email}")
        return False
    return user


def create_access_token(email: str, user_id: UUID, time_delta: timedelta) -> str:
    payload = {
        "sub": email,
        "id": str(user_id),
        "exp": datetime.now(timezone.utc) + time_delta
    }
    return jwt.encode(payload, ACCESS_TOKEN_SECRET_KEY, algorithm=ACCESS_TOKEN_ALGORITHM)


def verify_token(token: str) -> models.TokenData:
    try:
        payload = jwt.decode(token, ACCESS_TOKEN_SECRET_KEY,
                             algorithms=[ACCESS_TOKEN_ALGORITHM])
        user_id: str = payload.get("id")
        return models.TokenData(user_id=user_id)
    except PyJWTError as e:
        logging.warning("Token verification failed")
        raise AuthenticationError()


def register_user(db: Session, request: models.RegisterUserRequest) -> None:
    try:
        new_user = User(
            email=request.email,
            first_name=request.first_name,
            last_name=request.last_name,
            password_hash=get_password_hash(request.password)
        )

        db.add(new_user)
        db.commit()
    except Exception as e:
        logging.error(
            f"Failed to register user with email: {request.email}, error: {str(e)}")
        raise


def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]) -> models.TokenData:
    return verify_token(token)


CurrentUser = Annotated[models.TokenData, Depends(get_current_user)]


def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session) -> models.Token | None:
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        logging.warning(
            f"Unsuccessful authentication attempt for user {form_data.username}")
        raise AuthenticationError()
    token = create_access_token(user.email, user.id, timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    return models.Token(
        access_token=token,
        token_type="bearer"
    )
