from db.db import engine, SessionLocal
from db import models
from db.crud import create_category, create_book

def init_db():
    """Создание таблиц и наполнение данными"""
    
    # Создаем таблицы
    print("📦 Создание таблиц...")
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        print("📝 Добавление данных...")
        
        # Создаем категории
        categories = [
            "Программирование",
            "Художественная литература",
            "Научная литература"
        ]
        
        for cat_title in categories:
            existing = db.query(models.Category).filter(
                models.Category.title == cat_title
            ).first()
            
            if not existing:
                create_category(db, cat_title)
                print(f"  ✅ Добавлена категория: {cat_title}")
            else:
                print(f"  ⏩ Категория уже существует: {cat_title}")
        
        # Получаем ID категорий
        cat_prog = db.query(models.Category).filter(
            models.Category.title == "Программирование"
        ).first()
        
        cat_hud = db.query(models.Category).filter(
            models.Category.title == "Художественная литература"
        ).first()
        
        cat_nauk = db.query(models.Category).filter(
            models.Category.title == "Научная литература"
        ).first()
        
        # Книги для категории "Программирование"
        books = [
            {
                "title": "Python. Полное руководство",
                "description": "Подробное руководство по Python от создателя языка",
                "price": 1500.0,
                "category_id": cat_prog.id
            },
            {
                "title": "SQL для начинающих",
                "description": "Базовый курс по SQL с примерами",
                "price": 800.0,
                "category_id": cat_prog.id
            },
            {
                "title": "Алгоритмы и структуры данных",
                "description": "Классическая книга по алгоритмам",
                "price": 2000.0,
                "category_id": cat_prog.id
            },
            # Книги для категории "Художественная литература"
            {
                "title": "Война и мир",
                "description": "Великий роман Льва Толстого",
                "price": 1200.0,
                "category_id": cat_hud.id
            },
            {
                "title": "Преступление и наказание",
                "description": "Роман Федора Достоевского",
                "price": 900.0,
                "category_id": cat_hud.id
            },
            # Книги для категории "Научная литература"
            {
                "title": "Краткая история времени",
                "description": "Книга Стивена Хокинга о Вселенной",
                "price": 1100.0,
                "category_id": cat_nauk.id
            },
            {
                "title": "Происхождение видов",
                "description": "Труд Чарльза Дарвина",
                "price": 950.0,
                "category_id": cat_nauk.id
            }
        ]
        
        for book in books:
            create_book(
                db,
                title=book["title"],
                description=book["description"],
                price=book["price"],
                category_id=book["category_id"]
            )
            print(f"  ✅ Добавлена книга: {book['title']}")
        
        print("\n🎉 База данных успешно инициализирована!")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()