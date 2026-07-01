from db.db import SessionLocal
from db import models
from db.crud import get_categories, get_books

def main():
    db = SessionLocal()
    
    try:
        print("\n" + "="*55)
        print("          📚 КАТАЛОГ КНИГ")
        print("="*55 + "\n")
        
        categories = get_categories(db)
        
        for category in categories:
            print(f"📂 {category.title.upper()}")
            print("-" * 35)
            
            books = db.query(models.Book).filter(
                models.Book.category_id == category.id
            ).all()
            
            if books:
                for book in books:
                    print(f"   📖 {book.title}")
                    print(f"      Описание: {book.description or 'Нет описания'}")
                    print(f"      💰 Цена: {book.price:.2f} руб.")
                    print()
            else:
                print("   ❗ Книг в этой категории пока нет\n")
            
            print("-" * 35 + "\n")
        
        print("="*55)
        print(f"📊 Всего категорий: {len(categories)}")
        print(f"📊 Всего книг: {len(get_books(db))}")
        print("="*55)
        
    except Exception as e:
        print(f"❌ Ошибка при чтении данных: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    main()