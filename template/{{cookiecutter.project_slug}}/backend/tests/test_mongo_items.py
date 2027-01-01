{%- if cookiecutter.enable_mongodb_crud %}
"""Tests for owner-scoped MongoDB CRUD."""

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest
from bson import ObjectId
from pydantic import ValidationError

from app.core.exceptions import NotFoundError
from app.repositories.mongo_item import MongoItemRepository
from app.schemas.mongo_item import MongoItemCreate, MongoItemUpdate


@pytest.mark.anyio
async def test_create_stores_owner_and_returns_inserted_id() -> None:
    inserted_id = ObjectId()
    collection = MagicMock()
    collection.insert_one = AsyncMock(return_value=SimpleNamespace(inserted_id=inserted_id))
    database = MagicMock()
    database.get_collection.return_value = collection
    repository = MongoItemRepository(database)

    result = await repository.create(
        owner_id="user-1",
        data=MongoItemCreate(name="Example"),
    )

    assert result.id == str(inserted_id)
    assert collection.insert_one.await_args.args[0]["owner_id"] == "user-1"


@pytest.mark.anyio
async def test_get_hides_items_not_owned_by_user() -> None:
    collection = MagicMock()
    collection.find_one = AsyncMock(return_value=None)
    database = MagicMock()
    database.get_collection.return_value = collection
    repository = MongoItemRepository(database)

    with pytest.raises(NotFoundError):
        await repository.get(item_id=str(ObjectId()), owner_id="other-user")


def test_update_rejects_null_name() -> None:
    with pytest.raises(ValidationError):
        MongoItemUpdate(name=None)
{%- endif %}
