"""Endpoint de salud, pensado para Docker, Render/Railway y AWS (ALB/ECS)."""

from typing import Annotated

from fastapi import APIRouter, Depends

from src.presentation.api.deps import get_settings
from src.presentation.schemas.common import HealthResponse
from src.shared.config import Settings

router = APIRouter(tags=["health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health check",
    description="Devuelve el estado del proceso. Lo usa el balanceador y los PaaS.",
)
async def health(
    settings: Annotated[Settings, Depends(get_settings)],
) -> HealthResponse:
    return HealthResponse(status="ok", environment=settings.environment)
