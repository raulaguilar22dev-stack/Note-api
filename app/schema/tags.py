from pydantic import Field
from sqlmodel import SQLModel
from datetime import datetime
from typing import Optional


class TagCreate(SQLModel):
    name: str = Field(max_length=50)


class TagResponse(SQLModel):
    id: int
    name: str
    created_at: datetime

    model_config = {"from_attributes": True}


class TagUpdate(SQLModel):
    name: Optional[str] = Field(default=None, max_length=50)


class TagPaginatedResponse(SQLModel):
    items: list[TagResponse]
    total: int
    skip: int
    limit: int

    model_config = {"from_attributes": True}
