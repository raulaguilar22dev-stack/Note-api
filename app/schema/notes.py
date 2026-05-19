from pydantic import Field
from sqlmodel import SQLModel
from datetime import datetime
from typing import Optional

from app.schema.tags import TagResponse


class NoteCreate(SQLModel):
    title: str = Field(max_length=50)
    content: str = Field(max_length=140)
    tags: list[int] = Field(default=[])
    is_favorite: bool = Field(default=False)
    is_state: bool = Field(default=False)


class NoteResponse(SQLModel):
    id: int
    title: str
    content: str
    is_favorite: bool
    is_state: bool
    created_at: datetime
    updated_at: datetime

    tags: list[TagResponse]

    model_config = {"from_attributes": True}


class NotesUpdate(SQLModel):
    title: Optional[str] = Field(default=None, max_length=50)
    content: Optional[str] = Field(default=None, max_length=140)
    tags: Optional[list[int]] = Field(default=None)
    is_favorite: Optional[bool] = Field(default=None)
    is_state: Optional[bool] = Field(default=None)


class NoteFilters(SQLModel):
    search: str | None = Field(default=None, min_length=2, max_length=100)
    tag_id: int | None = Field(default=None, ge=1)
    is_favorite: bool | None = None
    is_state: bool | None = None
    sort: str = "created_at"
    order: str = "desc"
    skip: int = 0
    limit: int = 10


class NotePaginatedResponse(SQLModel):
    items: list[NoteResponse]
    total: int
    filters: NoteFilters
