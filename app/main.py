from fastapi import FastAPI

from app.api.routers import books
from app.core.config import settings
from app.core.logging import configure_logging
from app.db.base import Base
from app.db.session import engine


def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description=settings.DESCRIPTION,
        docs_url=f"{settings.API_PREFIX}/docs",
        openapi_url=f"{settings.API_PREFIX}/openapi.json",
    )

    app.include_router(books.router, prefix=settings.API_PREFIX)

    @app.on_event("startup")
    def startup_event() -> None:
        if settings.ENVIRONMENT == "development":
            Base.metadata.create_all(bind=engine)

    return app


app = create_app()
