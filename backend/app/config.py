from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/app_db"
    SECRET_KEY: str = "your-secret-key-here"
    APP_ENV: str = "development"
    HASH_SCHEME: str = "argon2id"
    ARGON2_TIME_COST: int = 2
    ARGON2_MEMORY_COST: int = 65536
    ARGON2_PARALLELISM: int = 1

    class Config:
        env_file = ".env"


settings = Settings()

