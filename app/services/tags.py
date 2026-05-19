from sqlmodel import select, func, Session

from app.models.models import Tag
from app.schema.tags import TagCreate, TagUpdate


def get_paginated_tags(session: Session, skip: int, limit: int):
    query_total = select(func.count()).select_from(Tag)
    items = session.exec(select(Tag).offset(skip).limit(limit)).all()
    total = session.exec(query_total).one()
    return items, total


def get_tag_by_id(session: Session, id):
    return session.exec(select(Tag).where(Tag.id == id)).first()


def update_tag_by_id(session: Session, id: int, tag_data: TagUpdate):
    tag = session.exec(select(Tag).where(Tag.id == id)).first()

    if not tag:
        return None

    update_data = tag_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(tag, field, value)
    session.commit()
    return tag


def tag_create(session: Session, tag_data: TagCreate) -> Tag:

    tag = Tag(**tag_data.model_dump())
    session.add(tag)
    session.commit()
    session.refresh(tag)

    return tag


def tag_delete(session: Session, id: int):
    tag = session.exec(select(Tag).where(Tag.id == id)).first()

    if not tag:
        return None

    session.delete(tag)
    session.commit()

    return {"ok": True}
