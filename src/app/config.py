"""애플리케이션 설정. 환경 변수(.env)에서 값을 읽어 타입 검증한다."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """환경 변수 기반 설정. `.env` 파일을 자동으로 읽는다."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # 앱 메타
    app_name: str = "fastapi-starter-kit"
    debug: bool = False

    # 서버
    host: str = "127.0.0.1"
    port: int = 8000

    # CORS 허용 오리진 (쉼표로 구분된 문자열을 환경 변수로 주입)
    cors_origins: str = "*"


@lru_cache
def get_settings() -> Settings:
    """설정 싱글턴. 매 요청마다 .env를 다시 읽지 않도록 캐싱한다."""
    return Settings()
