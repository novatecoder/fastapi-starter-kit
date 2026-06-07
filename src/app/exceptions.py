"""공통 예외 + 핸들러. 모든 에러 응답을 동일한 JSON 형식으로 통일한다."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    """도메인 에러의 기반 클래스.

    핸들러가 status_code와 message를 일관된 형식으로 직렬화한다.
    """

    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundError(AppError):
    """리소스를 찾지 못했을 때."""

    def __init__(self, message: str = "리소스를 찾을 수 없습니다.") -> None:
        super().__init__(message, status_code=404)


def register_exception_handlers(app: FastAPI) -> None:
    """앱에 공통 예외 핸들러를 등록한다."""

    @app.exception_handler(AppError)
    async def handle_app_error(_: Request, exc: AppError) -> JSONResponse:
        # 에러 응답 형식 일관성 유지: {"error": {...}}
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"message": exc.message, "status": exc.status_code}},
        )
