"""기본 스모크 테스트. health + items CRUD 경로를 검증한다."""

from fastapi.testclient import TestClient

from app.main import create_app

client = TestClient(create_app())


def test_health() -> None:
    """헬스 체크는 200 + status=ok."""
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_create_and_get_item() -> None:
    """아이템 생성 후 조회가 일치한다."""
    created = client.post("/items", json={"name": "노트북", "price": 1500.0})
    assert created.status_code == 201
    item_id = created.json()["id"]

    fetched = client.get(f"/items/{item_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "노트북"


def test_get_missing_item_returns_404() -> None:
    """없는 아이템 조회는 공통 에러 형식으로 404."""
    res = client.get("/items/99999")
    assert res.status_code == 404
    assert "error" in res.json()


def test_create_item_validation_error() -> None:
    """잘못된 입력(음수 가격)은 422."""
    res = client.post("/items", json={"name": "x", "price": -1})
    assert res.status_code == 422
