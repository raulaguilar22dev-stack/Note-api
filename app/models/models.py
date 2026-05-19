from datetime import datetime, timezone

from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, ForeignKey, Integer


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class NoteTag(SQLModel, table=True):
    note_id: int = Field(
        sa_column=Column(
            Integer, ForeignKey("note.id", ondelete="CASCADE"), primary_key=True
        ),
    )
    tag_id: int = Field(
        sa_column=Column(
            Integer, ForeignKey("tag.id", ondelete="CASCADE"), primary_key=True
        ),
    )


class Note(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=50)
    content: str = Field(max_length=140)
    is_favorite: bool = Field(default=False)
    is_state: bool = Field(default=False)
    created_at: datetime = Field(default_factory=_utcnow)
    updated_at: datetime = Field(
        default_factory=_utcnow, sa_column_kwargs={"onupdate": _utcnow}
    )

    tags: list["Tag"] = Relationship(back_populates="notes", link_model=NoteTag)


class Tag(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=50)
    created_at: datetime = Field(default_factory=_utcnow)

    notes: list["Note"] = Relationship(back_populates="tags", link_model=NoteTag)
