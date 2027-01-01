{%- if cookiecutter.enable_mongodb_crud %}
"""Schemas for the optional MongoDB CRUD example."""

from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class MongoItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=2000)


class MongoItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=2000)

    @field_validator("name")
    @classmethod
    def name_cannot_be_null(cls, value: str | None) -> str | None:
        if value is None:
            raise ValueError("name cannot be null")
        return value


class MongoItemRead(BaseModel):
    id: str
    name: str
    description: str | None = None
    created_at: datetime
{%- endif %}
