"""Punto de composición de dependencias de FastAPI.

Los routers piden abstracciones y aquí se deciden las implementaciones
concretas. Por ahora solo se necesita la configuración.
"""

from fastapi import Request

from src.shared.config import Settings


def get_settings(request: Request) -> Settings:
    return request.app.state.settings
