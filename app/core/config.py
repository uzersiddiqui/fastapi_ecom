from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Book CRUD Service"
    VERSION: str = "0.1.0"
    DESCRIPTION: str = "APIs for managing books with create, read, update, and delete operations."
    ENVIRONMENT: str = "production"
    DATABASE_URL: str = "postgresql+psycopg://postgres:password@localhost:5432/books_db"
    API_PREFIX: str = "/api/v1"

    class Config:
        env_file = Path(__file__).resolve().parents[2] / ".env"
        env_file_encoding = "utf-8"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if self.ENVIRONMENT == "development":
            self.DATABASE_URL = "sqlite:///./books.db"


settings = Settings()
