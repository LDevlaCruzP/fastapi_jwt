"""Composición raíz de la aplicación (app factory).

Aquí se conectan las capas. Es el único lugar que conoce todas a la vez.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.infrastructure.db.base import Base
from src.presentation.api.routes import health
from src.shared.config import Settings, get_settings
from src.shared.database import Database
from src.shared.exceptions import DomainError


@asynccontextmanager
async def lifespan(app: FastAPI):
    database: Database = app.state.database
    yield
    await database.dispose()


def create_app(
    settings: Settings | None = None, database: Database | None = None
) -> FastAPI:
    settings = settings or get_settings()
    database = database or Database(settings.database_url, metadata=Base.metadata)

    app = FastAPI(
        title="FastAPI JWT API",
        description=(
            "API de práctica: Clean Architecture, SOLID, JWT, "
            "PostgreSQL y OpenAPI/Swagger. Monolito v1 preparado para v2."
        ),
        version="0.1.0",
        lifespan=lifespan,
        openapi_tags=[
            {"name": "health", "description": "Estado del servicio"},
        ],
    )

    app.state.settings = settings
    app.state.database = database

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.exception_handler(DomainError)
    async def domain_error_handler(_: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message, "code": exc.code},
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        _: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content={
                "detail": "Datos de entrada inválidos",
                "code": "validation_error",
                "errors": exc.errors(),
            },
        )

    app.include_router(health.router, prefix="/api/v1")

    return app


app = create_app()
