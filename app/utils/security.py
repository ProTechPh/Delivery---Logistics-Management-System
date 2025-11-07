from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

from app.config import settings


api_token_header = APIKeyHeader(name="X-API-Token", auto_error=False)


async def verify_api_token(api_token: str | None = Security(api_token_header)) -> None:
    if not settings.api_token:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API token is not configured",
        )

    if api_token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API token",
        )

    if api_token != settings.api_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API token",
        )

