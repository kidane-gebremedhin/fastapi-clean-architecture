from fastapi import HTTPException


class TodoError(HTTPException):
    """Base exception for todo-related errors"""
    pass


class TodoNotFoundError(TodoError):
    def __init__(self, todo_id=None):
        message = "Todo not found" if not todo_id else f"Todo with id {todo_id} not found"
        super().__init__(status_code=404, detail=message)


class TodoCreationError(TodoError):
    def __init__(self, error: str):
        super().__init__(status_code=500,
                         detail=f"Failed to create a todo: {error}")


class UserError(HTTPException):
    """Base exception for user related errors"""
    pass


class UserNotFoundError(UserError):
    def __init__(self, user_id=None):
        message = "User not found" if not user_id else f"User with id {user_id} not found"
        super().__init__(status_code=404, detail=message)


class UserCreationError(UserError):
    def __init__(self, error: str):
        super().__init__(status_code=500,
                         detail=f"Failed to create a user: {error}")


class PasswordMismatchError(UserError):
    def __init__(self):
        super().__init__(status_code=400, detail="New passwords do not match")


class InvalidPasswordError(UserError):
    def __init__(self):
        super().__init__(status_code=401, detail=f"Current password is incorrect")


class AuthenticationError(HTTPException):
    def __init__(self, message: str = "Could not validate user"):
        super().__init__(status_code=401, detail=message)
