# Запуск Bereke Mentor без Docker

## Требования

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+ (или SQLite для упрощения)
- npm или yarn

## Быстрый старт

### 1. Backend (FastAPI)

```bash
# Перейти в директорию backend
cd backend

# Создать виртуальное окружение
python -m venv venv

# Активировать виртуальное окружение
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt

# Создать .env файл
copy .env.example .env
# Или создать вручную (см. ниже)

# Запустить сервер
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend (React)

Откройте новый терминал:

```bash
# Перейти в директорию frontend
cd frontend

# Установить зависимости
npm install

# Запустить dev сервер
npm start
```

## Настройка .env для backend

Создайте файл `backend/.env`:

```env
# Database - используем SQLite для упрощения
DATABASE_URL=sqlite+aiosqlite:///./bereke_mentor.db
# Или PostgreSQL:
# DATABASE_URL=postgresql://bereke_user:bereke_pass@localhost:5432/bereke_mentor

POSTGRES_USER=bereke_user
POSTGRES_PASSWORD=bereke_pass
POSTGRES_DB=bereke_mentor

# JWT
SECRET_KEY=bereke-secret-key-change-in-production-use-strong-random-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# DeepSeek AI
DEEPSEEK_API_KEY=sk-b78cada5a61c42188e095daf0ce76c5f
DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions
DEEPSEEK_MODEL=deepseek-chat

# Redis (опционально, можно без него)
REDIS_URL=redis://localhost:6379/0

# App
ENVIRONMENT=development
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
LOG_LEVEL=INFO
```

## Настройка Frontend

Создайте файл `frontend/.env`:

```env
REACT_APP_API_URL=http://localhost:8000
```

## Использование SQLite вместо PostgreSQL

Для упрощения можно использовать SQLite. Нужно:
1. Добавить `aiosqlite` в requirements.txt
2. Изменить DATABASE_URL на SQLite
3. Обновить database.py для поддержки SQLite

## Инициализация БД

После первого запуска backend:

```bash
cd backend
python init_db.py
```

## Доступ

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

