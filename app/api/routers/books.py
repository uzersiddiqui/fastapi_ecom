from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.book import BookCreate, BookRead, BookUpdate
from app.services.book_service import BookService

router = APIRouter()
service = BookService()


@router.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(*, db: Session = Depends(get_db), payload: BookCreate) -> BookRead:
    return service.create_book(db=db, payload=payload)


@router.get("/books", response_model=List[BookRead])
def list_books(
    db: Session = Depends(get_db),
    limit: int = 50,
    offset: int = 0,
) -> List[BookRead]:
    return service.list_books(db=db, limit=limit, offset=offset)


@router.get("/books/{book_id}", response_model=BookRead)
def get_book(*, db: Session = Depends(get_db), book_id: int) -> BookRead:
    book = service.get_book(db=db, book_id=book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book


@router.put("/books/{book_id}", response_model=BookRead)
def update_book(
    *,
    db: Session = Depends(get_db),
    book_id: int,
    payload: BookUpdate,
) -> BookRead:
    updated = service.update_book(db=db, book_id=book_id, payload=payload)
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return updated


@router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(*, db: Session = Depends(get_db), book_id: int) -> None:
    deleted = service.delete_book(db=db, book_id=book_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
