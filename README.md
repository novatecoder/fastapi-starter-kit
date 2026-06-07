# fastapi-starter-kit

FastAPI 백엔드 API를 빠르게 시작하기 위한 개인 템플릿. `uv` + `ruff` + `pytest`, `src` 레이아웃, Pydantic 설정·공통 에러 핸들링·예제 라우터를 기본 포함한다.

## 기술 스택

- **Python 3.12+**
- **FastAPI** + **Uvicorn**
- **Pydantic v2** + **pydantic-settings** (환경 변수 타입 검증)
- **uv** (의존성·실행), **ruff** (린트·포맷), **pytest** (테스트)

## 주요 기능

- `create_app()` 팩토리 패턴 (테스트에서 독립 인스턴스 생성)
- 환경 변수 기반 설정 (`.env` 자동 로드, `.env.example` 제공)
- 공통 예외 + 핸들러 — 모든 에러 응답을 `{"error": {...}}` 형식으로 통일
- 예제 라우터 2종: `/health`(헬스 체크), `/items`(CRUD 패턴 참고 구현)
- CORS 미들웨어, 기본 스모크 테스트 4종

## 빠른 시작

```bash
# 1) 의존성 설치 (개발 도구 포함)
uv sync --extra dev

# 2) 환경 변수 준비
cp .env.example .env

# 3) 개발 서버 실행
uv run uvicorn app.main:app --reload --app-dir src

# 4) 문서 확인
#   http://127.0.0.1:8000/docs
```

## 자주 쓰는 명령어

```bash
uv run pytest          # 테스트
uv run ruff check .    # 린트
uv run ruff format .   # 포맷
```

## 프로젝트 구조

```
src/app/
├── main.py          # 엔트리포인트 (create_app 팩토리)
├── config.py        # Pydantic 설정 (환경 변수)
├── exceptions.py    # 공통 예외 + 핸들러
└── routers/
    ├── health.py    # 헬스 체크
    └── items.py     # 예제 CRUD
tests/
└── test_api.py      # 스모크 테스트
```

## 새 프로젝트로 쓰는 법

1. 이 repo를 템플릿으로 사용하거나 clone 후 `.git` 제거하고 새로 init
2. `pyproject.toml`의 `name`·`description` 변경
3. `routers/items.py`를 실제 도메인 라우터로 교체, 인메모리 저장소를 DB/Repository로 대체
