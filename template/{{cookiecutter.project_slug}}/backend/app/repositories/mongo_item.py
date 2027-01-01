{%- if cookiecutter.enable_mongodb_crud %}
"""MongoDB persistence for the optional CRUD example."""

from datetime import UTC, datetime
from typing import Any

from bson import ObjectId
from pymongo import DESCENDING, ReturnDocument
from pymongo.asynchronous.database import AsyncDatabase

from app.core.exceptions import NotFoundError
from app.schemas.mongo_item import MongoItemCreate, MongoItemRead, MongoItemUpdate


class MongoItemRepository:
    """Owner-scoped CRUD operations for MongoDB items."""

    def __init__(self, database: AsyncDatabase) -> None:
        self.collection = database.get_collection("mongo_items")

    async def list(self, *, owner_id: str, skip: int = 0, limit: int = 50) -> list[MongoItemRead]:
        cursor = (
            self.collection.find({"owner_id": owner_id})
            .sort("created_at", DESCENDING)
            .skip(skip)
            .limit(limit)
        )
        documents = await cursor.to_list(length=limit)
        return [self._to_read(document) for document in documents]

    async def create(self, *, owner_id: str, data: MongoItemCreate) -> MongoItemRead:
        document = data.model_dump()
        document.update(owner_id=owner_id, created_at=datetime.now(UTC))
        result = await self.collection.insert_one(document)
        document["_id"] = result.inserted_id
        return self._to_read(document)

    async def get(self, *, item_id: str, owner_id: str) -> MongoItemRead:
        object_id = self._parse_id(item_id)
        document = await self.collection.find_one({"_id": object_id, "owner_id": owner_id})
        if document is None:
            raise NotFoundError("Mongo item not found")
        return self._to_read(document)

    async def update(self, *, item_id: str, owner_id: str, data: MongoItemUpdate) -> MongoItemRead:
        object_id = self._parse_id(item_id)
        changes = data.model_dump(exclude_unset=True)
        if changes:
            changes["updated_at"] = datetime.now(UTC)
            document = await self.collection.find_one_and_update(
                {"_id": object_id, "owner_id": owner_id},
                {"$set": changes},
                return_document=ReturnDocument.AFTER,
            )
        else:
            document = await self.collection.find_one({"_id": object_id, "owner_id": owner_id})
        if document is None:
            raise NotFoundError("Mongo item not found")
        return self._to_read(document)

    async def delete(self, *, item_id: str, owner_id: str) -> None:
        object_id = self._parse_id(item_id)
        result = await self.collection.delete_one({"_id": object_id, "owner_id": owner_id})
        if result.deleted_count == 0:
            raise NotFoundError("Mongo item not found")

    @staticmethod
    def _parse_id(item_id: str) -> ObjectId:
        if not ObjectId.is_valid(item_id):
            raise NotFoundError("Mongo item not found")
        return ObjectId(item_id)

    @staticmethod
    def _to_read(document: dict[str, Any]) -> MongoItemRead:
        return MongoItemRead(
            id=str(document["_id"]),
            name=document["name"],
            description=document.get("description"),
            created_at=document["created_at"],
        )
{%- endif %}
