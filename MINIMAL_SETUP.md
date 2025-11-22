# Bereke Mentor - Минимальная версия

## Что осталось

### Backend (минимальный)
- **Chat API**: 
  - `GET /api/v1/chat/messages` - получить сообщения
  - `POST /api/v1/chat/message` - отправить сообщение AI
- **Gamification API**:
  - `GET /api/v1/gamification/xp` - получить XP и уровень
- **Auth API**:
  - `GET /api/v1/auth/me` - информация о пользователе

### Frontend (минимальный)
- Только страница **Chat** с:
  - Чат интерфейс
  - XP бар с уровнем и прогрессом
  - Уведомления о получении XP и повышении уровня

### База данных
- SQLite (bereke_mentor.db)
- Таблицы: users, conversations, messages, user_xp, user_badges
- Дефолтный пользователь создается автоматически

### Геймификация
- Простая система XP и уровней
- 5 XP за сообщение
- Уровень = sqrt(XP/100) + 1
- Прогресс бар до следующего уровня

## Запуск

```bash
.\RUN_WITHOUT_DOCKER.bat
```

Или вручную:
```bash
# Backend
cd backend
.\start.bat

# Frontend (в другом терминале)
cd frontend
.\start.bat
```

## Endpoints

Всего **4 endpoint**:
1. `GET /api/v1/auth/me` - пользователь
2. `GET /api/v1/chat/messages` - сообщения
3. `POST /api/v1/chat/message` - отправить сообщение
4. `GET /api/v1/gamification/xp` - XP и уровень

