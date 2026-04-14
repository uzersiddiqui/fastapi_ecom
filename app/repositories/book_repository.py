from sqlalchemy.orm import Session

from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate


class BookRepository:
    def get(self, db: Session, book_id: int) -> Book | None:
        return db.query(Book).filter(Book.id == book_id).first()

    def list(self, db: Session, limit: int = 100, offset: int = 0) -> list[Book]:
        return db.query(Book).offset(offset).limit(limit).all()

    def create(self, db: Session, payload: BookCreate) -> Book:
        book = Book(**payload.model_dump())
        db.add(book)
        db.commit()
        db.refresh(book)
        return book

    def update(self, db: Session, book: Book, payload: BookUpdate) -> Book:
        for field, value in payload.model_dump(exclude_none=True).items():
            setattr(book, field, value)
        db.add(book)
        db.commit()
        db.refresh(book)
        return book

    def delete(self, db: Session, book: Book) -> None:
        db.delete(book)
        db.commit()
