{%- if cookiecutter.enable_mongodb_crud %}
"""MongoDB dependency backed by the application lifespan client."""

from typing import Annotated

from fastapi import Depends, Request
from pymongo.asynchronous.database import AsyncDatabase


def get_mongodb(request: Request) -> AsyncDatabase:
    """Return the MongoDB database initialized during application startup."""
    return request.state.mongodb


MongoDatabase = Annotated[AsyncDatabase, Depends(get_mongodb)]
{%- endif %}
