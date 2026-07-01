from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.db import get_db
from app.db import crud, models
from app.schemas import BookCreate, BookUpdate, BookResponse, BookWithCategoryResponse

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/", response_model=List[BookWithCategoryResponse])
def get_books(
    category_id: Optional[int] = Query(None, description="Фильтр по категории"),
    db: Session = Depends(get_db)
):
    if category_id:
        category = crud.get_category_by_id(db, category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        books = crud.get_books_by_category(db, category_id)
    else:
        books = crud.get_books(db)
    
    result = []
    for book in books:
        book_dict = {
            "id": book.id,
            "title": book.title,
            "description": book.description,
            "price": book.price,
            "url": book.url,
            "category_id": book.category_id,
            "category_title": book.category.title if book.category else None
        }
        result.append(book_dict)
    return result

@router.get("/{book_id}", response_model=BookWithCategoryResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return {
        "id": book.id,
        "title": book.title,
        "description": book.description,
        "price": book.price,
        "url": book.url,
        "category_id": book.category_id,
        "category_title": book.category.title if book.category else None
    }

@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    category = crud.get_category_by_id(db, book.category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return crud.create_book(
        db,
        title=book.title,
        description=book.description,
        price=book.price,
        category_id=book.category_id,
        url=book.url
    )

@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    existing = crud.get_book_by_id(db, book_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    
    if book.category_id is not None:
        category = crud.get_category_by_id(db, book.category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
    
    update_data = book.dict(exclude_unset=True)
    return crud.update_book(db, book_id, **update_data)

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    crud.delete_book(db, book_id)
    return None