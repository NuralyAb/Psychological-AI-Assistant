# Bereke Mentor - Запуск без Docker - Summary

## ✅ Что было сделано

### 1. Добавлена поддержка SQLite
- Добавлен `aiosqlite` в requirements.txt
- Обновлен `backend/app/core/database.py` для поддержки SQLite
- Обновлены модели для совместимости с SQLite (JSON вместо JSONB)
- Настройки по умолчанию используют SQLite (не требует установки PostgreSQL)

### 2. Созданы скрипты запуска
- `backend/start.bat` - автоматический запуск backend
- `frontend/start.bat` - автоматический запуск frontend
- `RUN_WITHOUT_DOCKER.bat` - запуск всего проекта одной кнопкой
- `backend/start.sh` и `frontend/start.sh` - для Linux/Mac

### 3. Обновлены настройки
- `backend/app/core/config.py` - добавлены значения по умолчанию
- Автоматическое создание .env файлов через скрипты
- SQLite БД создается автоматически

### 4. Исправлена совместимость
- JSONB → JSON для SQLite совместимости
- Улучшена обработка ошибок в init_db.py
- Улучшена обработка ошибок в main.py

### 5. Создана документация
- `QUICK_START.md` - быстрый старт
- `START_LOCAL.md` - подробная инструкция
- `README_NO_DOCKER.md` - полная документация
- `КАК_ЗАПУСТИТЬ.txt` - простая текстовая инструкция

## 🚀 Как запустить

### Самый простой способ:
Дважды кликните на `RUN_WITHOUT_DOCKER.bat`

### Или вручную:

**Терминал 1 (Backend):**
```powershell
cd backend
.\start.bat
```

**Терминал 2 (Frontend):**
```powershell
cd frontend
.\start.bat
```

## 📋 Что нужно установить

- Python 3.11+ (у вас уже есть 3.12.1 ✓)
- Node.js 18+ (у вас уже есть v22.13.1 ✓)

## 🌐 Доступ

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 📁 Измененные файлы

### Backend:
- `requirements.txt` - добавлен aiosqlite
- `app/core/config.py` - значения по умолчанию
- `app/core/database.py` - поддержка SQLite
- `app/models/quiz.py` - JSON вместо JSONB
- `app/models/analytics.py` - JSON вместо JSONB
- `app/main.py` - улучшена обработка ошибок
- `init_db.py` - улучшена обработка ошибок
- `start.bat` / `start.sh` - скрипты запуска

### Frontend:
- `start.bat` / `start.sh` - скрипты запуска

### Корень проекта:
- `RUN_WITHOUT_DOCKER.bat` - автозапуск
- `QUICK_START.md` - быстрый старт
- `START_LOCAL.md` - подробная инструкция
- `README_NO_DOCKER.md` - полная документация
- `КАК_ЗАПУСТИТЬ.txt` - простая инструкция

## ✅ Готово к использованию!

Теперь проект можно запустить без Docker, просто выполнив:
```powershell
.\RUN_WITHOUT_DOCKER.bat
```

Или следуя инструкциям в `КАК_ЗАПУСТИТЬ.txt`

