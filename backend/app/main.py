from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse
from app.auth import hash_password
from app.logger import logger

app = FastAPI(
    title="User Registration API",
    description="API for user registration with Argon2id password hashing",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://frontend:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post(
    "/api/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {"description": "Пользователь с таким логином уже существует"},
        422: {"description": "Ошибка валидации данных"}
    }
)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    logger.info(f"Попытка регистрации пользователя: {user_data.login}")

    existing_user = db.query(User).filter(User.login == user_data.login).first()
    if existing_user:
        logger.error(f"Регистрация не удалась: логин {user_data.login} уже занят")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким логином уже существует"
        )

    password_hash = hash_password(user_data.password)

    new_user = User(
        login=user_data.login,
        password_hash=password_hash
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        logger.info(f"Пользователь {user_data.login} успешно зарегистрирован")
        return UserResponse(message="user создан")
    except IntegrityError:
        db.rollback()
        logger.error(f"Ошибка целостности данных при регистрации: {user_data.login}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким логином уже существует"
        )

