from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session

from app.schema import NoteCreate, NoteResponse, NotesUpdate, NotePaginatedResponse
from app.database import get_session
from app.schema.notes import NoteFilters
from app.services.notes import (
    note_delete,
    archive_toggle,
    favorite_toggle,
    get_note_by_id,
    filters_notes,
    note_update,
    note_post,
)

router = APIRouter()


@router.get("/notes", response_model=NotePaginatedResponse)
async def get_notes(
    session: Session = Depends(get_session),
    filters: NoteFilters = Depends(),
):
    items, total = filters_notes(session, filters)
    items_response = [NoteResponse.model_validate(n) for n in items]

    return NotePaginatedResponse(
        items=items_response,
        total=total,
        filters=filters,
    )


@router.get("/notes/{id}", response_model=NoteResponse)
async def get_one_note(id: int, session: Session = Depends(get_session)):
    note = get_note_by_id(session, id)
    if not note:
        raise HTTPException(status_code=404, detail="Nota no encontrada")

    return note


@router.post("/notes/{id}/favorite", response_model=NoteResponse, status_code=200)
async def toggle_favorite(id: int, session: Session = Depends(get_session)):
    note = favorite_toggle(id, session)
    if not note:
        raise HTTPException(404, detail="Nota no encontrada")
    return note


@router.post("/notes/{id}/archive", response_model=NoteResponse, status_code=200)
async def toggle_archive(id: int, session: Session = Depends(get_session)):
    note = archive_toggle(id, session)
    if not note:
        raise HTTPException(404, detail="Nota no encontrada")
    return note


@router.post("/notes", response_model=NoteResponse, status_code=201)
async def post_notes(note_data: NoteCreate, session: Session = Depends(get_session)):
    note = note_post(session, note_data)

    if isinstance(note, set):
        raise HTTPException(status_code=404, detail=f"Tags no encontrados: {note}")

    return note


@router.patch("/notes/{id}", response_model=NoteResponse, status_code=200)
async def update_notes(
    id: int, note_data: NotesUpdate, session: Session = Depends(get_session)
):
    note = note_update(session, note_data, id)

    if note is None:
        raise HTTPException(status_code=404, detail="Nota no encontrada")

    if isinstance(note, set):
        raise HTTPException(
            status_code=404,
            detail=f"Tags no encontrados: {note}",
        )

    return note


@router.delete("/notes/{id}", status_code=204)
async def delete_notes(id: int, session: Session = Depends(get_session)):
    note = note_delete(session, id)
    if not note:
        raise HTTPException(status_code=404, detail="nota no encontrada")
    return note
