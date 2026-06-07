"""헬스 체크 라우터. 배포·모니터링에서 생존 확인용으로 쓴다."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """헬스 체크 응답 모델."""

    status: str
    app: str


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """서버 생존 여부를 반환한다."""
    from app.config import get_settings

    return HealthResponse(status="ok", app=get_settings().app_name)
