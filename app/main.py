from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import categories, books
from app.db.db import engine
from app.db import models

# Создание таблиц (если их нет)
models.Base.metadata.create_all(bind=engine)

# Создание приложения FastAPI
app = FastAPI(
    title="Book API",
    description="API для управления каталогом книг",
    version="1.0.0"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутеров
app.include_router(categories.router)
app.include_router(books.router)

# Health check
@app.get("/health", tags=["Health"])
def health_check():
    """Проверка работоспособности API"""
    return {"status": "ok", "message": "API is running"}

@app.get("/", tags=["Root"])
def root():
    """Корневой эндпоинт"""
    return {
        "message": "Welcome to Book API",
        "docs": "/docs",
        "health": "/health"
    }