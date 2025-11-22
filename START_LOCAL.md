# 🚀 Запуск Bereke Mentor без Docker

Простая инструкция для запуска проекта локально на Windows.

## 📋 Требования

- **Python 3.11+** - [Скачать](https://www.python.org/downloads/)
- **Node.js 18+** - [Скачать](https://nodejs.org/)
- Git (опционально)

## 🎯 Быстрый запуск (2 терминала)

### Терминал 1: Backend

```powershell
# Перейти в директорию backend
cd backend

# Запустить скрипт (создаст venv, установит зависимости, запустит сервер)
.\start.bat
```

Или вручную:
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python init_db.py
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Терминал 2: Frontend

Откройте **новый терминал PowerShell**:

```powershell
# Перейти в директорию frontend
cd frontend

# Запустить скрипт
.\start.bat
```

Или вручную:
```powershell
cd frontend
npm install
npm start
```

## 🌐 Доступ к приложению

После запуска обоих серверов:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📝 Первый запуск

1. **Backend** автоматически создаст БД SQLite при первом запуске
2. Скрипт `init_db.py` создаст тестовые данные (квизы, материалы)
3. Зарегистрируйте первого пользователя через UI

## ⚙️ Настройки

### Backend (.env)
Файл `backend/.env` уже создан с настройками:
- SQLite БД (не требует установки PostgreSQL
- DeepSeek API ключ уже настроен
- CORS разрешен для localhost:3000

### Frontend (.env)
Файл `frontend/.env` уже создан:
- API URL: http://localhost:8000

## 🔧 Если что-то не работает

### Backend не запускается:
```powershell
# Проверить Python
python --version

# Переустановить зависимости
cd backend
venv\Scripts\activate
pip install -r requirements.txt --force-reinstall
```

### Frontend не запускается:
```powershell
# Очистить кэш и переустановить
cd frontend
rm -r node_modules
rm package-lock.json
npm install
npm start
```

### Порт занят:
- Backend: измените порт в `start.bat` (по умолчанию 8000)
- Frontend: измените порт в `package.json` или используйте `PORT=3001 npm start`

## 📦 Использование PostgreSQL (опционально)

Если хотите использовать PostgreSQL вместо SQLite:

1. Установите PostgreSQL
2. Создайте БД: `createdb bereke_mentor`
3. В `backend/.env` измените:
   ```
   DATABASE_URL=postgresql://bereke_user:bereke_pass@localhost:5432/bereke_mentor
   ```

## ✅ Готово!

После запуска обоих серверов откройте http://localhost:3000 и начните использовать Bereke Mentor!

