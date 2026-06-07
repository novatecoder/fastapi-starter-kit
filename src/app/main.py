"""애플리케이션 엔트리포인트. create_app 팩토리로 앱을 구성한다."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.exceptions import register_exception_handlers
from app.routers import health, items


def create_app() -> FastAPI:
    """FastAPI 앱을 생성·구성해 반환한다.

    팩토리 패턴: 테스트에서 독립된 앱 인스턴스를 만들 수 있다.
    """
    settings = get_settings()

    app = FastAPI(title=settings.app_name, debug=settings.debug)

    # CORS — 쉼표 구분 문자열을 리스트로 변환
    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins or ["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_exception_handlers(app)
    app.include_router(health.router)
    app.include_router(items.router)
    return app


app = create_app()
