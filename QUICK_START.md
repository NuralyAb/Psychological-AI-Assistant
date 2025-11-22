# 🚀 Быстрый запуск Bereke Mentor БЕЗ Docker

## ✅ У вас уже установлено:
- Python 3.12.1 ✓
- Node.js v22.13.1 ✓

## 🎯 Запуск в 2 шага

### Шаг 1: Запустить Backend

Откройте PowerShell в директории проекта и выполните:

```powershell
cd backend
.\start.bat
```

Скрипт автоматически:
- Создаст виртуальное окружение Python
- Установит все зависимости
- Создаст БД SQLite
- Запустит сервер на http://localhost:8000

**Оставьте этот терминал открытым!**

### Шаг 2: Запустить Frontend

Откройте **НОВЫЙ терминал PowerShell** и выполните:

```powershell
cd frontend
.\start.bat
```

Скрипт автоматически:
- Установит зависимости npm
- Запустит React dev server на http://localhost:3000

## 🌐 Готово!

Откройте в браузере: **http://localhost:3000**

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 📝 Первое использование

1. Зарегистрируйте нового пользователя
2. Войдите в систему
3. Начните общаться с Bereke Mentor в разделе "Чат с ментором"

## ⚠️ Если скрипты не работают

### Backend вручную:
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python init_db.py
python -m uvicorn app.main:app --reload --port 8000
```

### Frontend вручную:
```powershell
cd frontend
npm install
npm start
```

## 🔧 Настройки

Все настройки уже в файлах:
- `backend/.env` - настройки backend (SQLite, DeepSeek API)
- `frontend/.env` - настройки frontend (API URL)

## 💡 Совет

Держите оба терминала открытыми - один для backend, другой для frontend.

