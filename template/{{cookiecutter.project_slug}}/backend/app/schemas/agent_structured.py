{%- if cookiecutter.use_pydantic_ai %}
"""Validated structured response for the AI extraction endpoint."""

from pydantic import BaseModel, Field


class StructuredAgentRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10_000)


class StructuredAgentOutput(BaseModel):
    summary: str = Field(min_length=1)
    key_points: list[str]
    action_items: list[str]
{%- endif %}
