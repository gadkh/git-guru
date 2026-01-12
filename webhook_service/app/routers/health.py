from fastapi import APIRouter, status, HTTPException
from ..schemas.health import PingResponse, HealthResponse
from ..services.health_service import get_ping, health_check

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/ping", response_model=PingResponse, status_code=status.HTTP_200_OK)
async def ping():
    return get_ping()

@router.get("/health", response_model=HealthResponse, status_code=status.HTTP_200_OK)
async def health():
    return health_check()