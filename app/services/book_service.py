from sqlalchemy.orm import Session

from app.models.book import Book
from app.repositories.book_repository import BookRepository
from app.schemas.book import BookCreate, BookUpdate


class BookService:
    def __init__(self, repository: BookRepository | None = None) -> None:
        self.repository = repository or BookRepository()

    def get_book(self, db: Session, book_id: int) -> Book | None:
        return self.repository.get(db=db, book_id=book_id)

    def list_books(self, db: Session, limit: int = 100, offset: int = 0) -> list[Book]:
        return self.repository.list(db=db, limit=limit, offset=offset)

    def create_book(self, db: Session, payload: BookCreate) -> Book:
        return self.repository.create(db=db, payload=payload)

    def update_book(self, db: Session, book_id: int, payload: BookUpdate) -> Book | None:
        book = self.repository.get(db=db, book_id=book_id)
        if book is None:
            return None
        return self.repository.update(db=db, book=book, payload=payload)

    def delete_book(self, db: Session, book_id: int) -> bool:
        book = self.repository.get(db=db, book_id=book_id)
        if book is None:
            return False
        self.repository.delete(db=db, book=book)
        return True
