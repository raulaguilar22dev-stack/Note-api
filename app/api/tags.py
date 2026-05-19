from sqlmodel import Session
from fastapi import APIRouter, Depends, Query, HTTPException

from app.schema.tags import TagResponse, TagCreate, TagUpdate, TagPaginatedResponse
from app.database import get_session
from app.services.tags import (
    get_paginated_tags,
    get_tag_by_id,
    update_tag_by_id,
    tag_create,
    tag_delete,
)


router = APIRouter()


@router.get("/tags", response_model=TagPaginatedResponse, status_code=200)
async def get_tags(
    session: Session = Depends(get_session),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
):
    items, total = get_paginated_tags(session, skip, limit)

    return TagPaginatedResponse(items=items, total=total, skip=skip, limit=limit)


@router.get("/tags/{id}", response_model=TagResponse, status_code=200)
async def get_one_tag(
    id: int,
    session: Session = Depends(get_session),
):
    tag = get_tag_by_id(session, id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrada")
    return tag


@router.post("/tags", response_model=TagResponse, status_code=201)
async def post_tag(tag_data: TagCreate, session: Session = Depends(get_session)):
    tag = tag_create(session, tag_data)
    return tag


@router.patch("/tags/{id}", response_model=TagResponse, status_code=200)
async def update_tag(
    tag_data: TagUpdate,
    id: int,
    session: Session = Depends(get_session),
):
    tag = update_tag_by_id(session, id, tag_data)

    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrada")

    return tag


@router.delete("/tags/{id}", status_code=204)
async def delete_tag(id: int, session: Session = Depends(get_session)):
    tag = tag_delete(session, id)

    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrada")

    return tag
