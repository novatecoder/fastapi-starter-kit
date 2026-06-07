"""예제 라우터. CRUD 패턴(Pydantic 입출력 검증 + 공통 예외)의 참고 구현.

실제 프로젝트에서는 이 인메모리 저장소를 DB/Repository로 교체한다.
"""

from fastapi import APIRouter, status
from pydantic import BaseModel, Field

from app.exceptions import NotFoundError

router = APIRouter(prefix="/items", tags=["items"])


class ItemCreate(BaseModel):
    """아이템 생성 입력."""

    name: str = Field(min_length=1, description="아이템 이름")
    price: float = Field(ge=0, description="가격 (0 이상)")


class Item(ItemCreate):
    """아이템 응답 (id 포함)."""

    id: int = Field(description="아이템 식별자")


# 데모용 인메모리 저장소 — 실제로는 DB로 교체
_items: dict[int, Item] = {}
_next_id = 1


@router.get("", response_model=list[Item])
async def list_items() -> list[Item]:
    """전체 아이템 목록을 반환한다."""
    return list(_items.values())


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(payload: ItemCreate) -> Item:
    """아이템을 생성한다."""
    global _next_id
    item = Item(id=_next_id, **payload.model_dump())
    _items[_next_id] = item
    _next_id += 1
    return item


@router.get("/{item_id}", response_model=Item)
async def get_item(item_id: int) -> Item:
    """단일 아이템을 조회한다. 없으면 404."""
    item = _items.get(item_id)
    if item is None:
        raise NotFoundError(f"아이템 {item_id}을(를) 찾을 수 없습니다.")
    return item
