import re
from pydantic import BaseModel, field_validator


class UserCreate(BaseModel):
    login: str
    password: str

    @field_validator("login")
    @classmethod
    def validate_login(cls, v: str) -> str:
        if len(v) < 3 or len(v) > 32:
            raise ValueError("Логин должен быть от 3 до 32 символов")
        if not re.match(r"^[a-zA-Z0-9._-]+$", v):
            raise ValueError("Логин может содержать только латиницу, цифры, точку, подчеркивание и дефис")
        return v

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Пароль должен быть не менее 8 символов")
        if not re.search(r"[A-Z]", v):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not re.search(r"[a-z]", v):
            raise ValueError("Пароль должен содержать хотя бы одну строчную букву")
        if not re.search(r"\d", v):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", v):
            raise ValueError("Пароль должен содержать хотя бы один спецсимвол")
        return v


class UserResponse(BaseModel):
    message: str


class ErrorResponse(BaseModel):
    detail: str

