{%- if cookiecutter.enable_mongodb_crud %}
"""Authenticated REST endpoints demonstrating MongoDB CRUD."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query, status

from app.api.deps import CurrentUser
from app.clients.mongodb import MongoDatabase
from app.repositories.mongo_item import MongoItemRepository
from app.schemas.mongo_item import MongoItemCreate, MongoItemRead, MongoItemUpdate

router = APIRouter()


def get_mongo_item_repository(database: MongoDatabase) -> MongoItemRepository:
    return MongoItemRepository(database)


MongoItemRepo = Annotated[MongoItemRepository, Depends(get_mongo_item_repository)]


@router.get("", response_model=list[MongoItemRead])
async def list_mongo_items(
    repository: MongoItemRepo,
    user: CurrentUser,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
) -> Any:
    return await repository.list(owner_id=str(user.id), skip=skip, limit=limit)


@router.post("", response_model=MongoItemRead, status_code=status.HTTP_201_CREATED)
async def create_mongo_item(
    data: MongoItemCreate,
    repository: MongoItemRepo,
    user: CurrentUser,
) -> Any:
    return await repository.create(owner_id=str(user.id), data=data)


@router.get("/{item_id}", response_model=MongoItemRead)
async def get_mongo_item(
    item_id: str,
    repository: MongoItemRepo,
    user: CurrentUser,
) -> Any:
    return await repository.get(item_id=item_id, owner_id=str(user.id))


@router.patch("/{item_id}", response_model=MongoItemRead)
async def update_mongo_item(
    item_id: str,
    data: MongoItemUpdate,
    repository: MongoItemRepo,
    user: CurrentUser,
) -> Any:
    return await repository.update(item_id=item_id, owner_id=str(user.id), data=data)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
async def delete_mongo_item(
    item_id: str,
    repository: MongoItemRepo,
    user: CurrentUser,
) -> None:
    await repository.delete(item_id=item_id, owner_id=str(user.id))
{%- endif %}
