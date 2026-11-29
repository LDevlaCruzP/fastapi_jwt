"""Configuración de la aplicación.

Esta capa es la única que lee variables de entorno. El resto del código recibe
un objeto ``Settings`` ya construido (inyección de dependencias).

Local:  .env -> pydantic-settings
Cloud:  variables de la plataforma / Secrets Manager -> pydantic-settings
El código no cambia: solo cambia de dónde vienen las variables.
"""

from functools import lru_cache
from typing import Any, Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    environment: Literal["local", "test", "staging", "production"] = "local"
    debug: bool = True
    database_url: str = (
        "postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_jwt"
    )
    secret_key: str = "dev-only-secret-change-me-please-32-chars"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = Field(default=30, gt=0)
    refresh_token_expire_days: int = Field(default=7, gt=0)
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:3000", "http://localhost:8000"]
    )

    @field_validator("secret_key")
    @classmethod
    def _require_strong_secret_in_production(cls, value: str, info: Any) -> str:
        if info.data.get("environment") == "production" and len(value) < 32:
            raise ValueError(
                "SECRET_KEY debe tener al menos 32 caracteres en production"
            )
        return value


@lru_cache
def get_settings() -> Settings:
    """Cacheado para no releer el .env en cada petición."""
    return Settings()
