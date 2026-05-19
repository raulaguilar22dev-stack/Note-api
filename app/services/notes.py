from sqlmodel import Session, select, func, asc, desc, col
from sqlalchemy.orm import selectinload

from app.models.models import Note, NoteTag, Tag
from app.schema.notes import NoteFilters, NotesUpdate, NoteCreate


def archive_toggle(id: int, session: Session):
    note = session.exec(select(Note).where(Note.id == id)).first()
    if not note:
        return None
    note.is_state = not note.is_state
    session.commit()
    return note


def favorite_toggle(id: int, session: Session):
    note = session.exec(select(Note).where(Note.id == id)).first()
    if not note:
        return None
    note.is_favorite = not note.is_favorite
    session.commit()
    return note


def note_delete(session: Session, id: int):
    note = session.exec(select(Note).where(Note.id == id)).first()
    if not note:
        return None
    session.delete(note)
    session.commit()

    return {"ok": True}


def get_note_by_id(session: Session, id: int):
    statement = select(Note).options(selectinload(Note.tags)).where(Note.id == id)  # type: ignore[arg-type]
    note = session.exec(statement).first()
    if not note:
        return None
    return note


def filters_notes(session: Session, filters: NoteFilters):
    statement = select(Note).options(selectinload(Note.tags))  # type: ignore[arg-type]
    conditions = []
    if filters.search:
        conditions.append(
            col(Note.title).contains(filters.search)
            | col(Note.content).contains(filters.search)
        )
    if filters.tag_id is not None:
        conditions.append(
            col(Note.id).in_(
                select(NoteTag.note_id).where(NoteTag.tag_id == filters.tag_id)
            )
        )
    if filters.is_favorite is not None:
        conditions.append(Note.is_favorite == filters.is_favorite)
    if filters.is_state is not None:
        conditions.append(Note.is_state == filters.is_state)
    for cond in conditions:
        statement = statement.where(cond)
    sort_col = Note.created_at if filters.sort == "created_at" else Note.updated_at
    order_func = desc if filters.order == "desc" else asc
    statement = statement.order_by(order_func(sort_col))
    query_total = select(func.count()).select_from(Note)
    for cond in conditions:
        query_total = query_total.where(cond)
    items = session.exec(statement.offset(filters.skip).limit(filters.limit)).all()
    total = session.exec(query_total).one()

    return items, total


def note_update(session: Session, note_data: NotesUpdate, id: int):
    note = session.exec(select(Note).where(Note.id == id)).first()

    if not note:
        return None

    update_data = note_data.model_dump(exclude_unset=True)
    tags_ids = update_data.pop("tags", None)

    if tags_ids is not None:
        db_tags = session.exec(select(Tag).where(col(Tag.id).in_(tags_ids))).all()
        if len(db_tags) != len(tags_ids):
            missing = set(tags_ids) - {t.id for t in db_tags}
            return missing

    for field, value in update_data.items():
        setattr(note, field, value)

    if tags_ids is not None:
        old_relations = session.exec(
            select(NoteTag).where(NoteTag.note_id == note.id)
        ).all()

        for rel in old_relations:
            session.delete(rel)
        for tag_id in tags_ids:
            session.add(NoteTag(note_id=note.id, tag_id=tag_id))  # type: ignore[arg-type]

    session.commit()
    note = session.exec(
        select(Note).where(Note.id == note.id).options(selectinload(Note.tags))  # type: ignore[arg-type]
    ).one()

    return note


def note_post(session: Session, note_data: NoteCreate):
    tags_ids = note_data.tags
    if tags_ids:
        db_tags = session.exec(select(Tag).where(col(Tag.id).in_(tags_ids))).all()
        if len(db_tags) != len(tags_ids):
            missing = set(tags_ids) - {t.id for t in db_tags}
            return missing

    note = Note(**note_data.model_dump(exclude={"tags"}))
    session.add(note)
    session.flush()

    note_id = note.id

    if note_id is None:
        raise RuntimeError("La nota no tiene id despues del flush")

    for tag_id in tags_ids:
        session.add(NoteTag(note_id=note_id, tag_id=tag_id))

    session.commit()

    note = session.exec(
        select(Note).where(Note.id == note.id).options(selectinload(Note.tags))  # type: ignore[arg-type]
    ).one()

    return note
