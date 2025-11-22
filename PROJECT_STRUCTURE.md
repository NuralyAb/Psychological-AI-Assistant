# Bereke Mentor - Структура проекта

## 📁 Структура директорий

```
BerekeTask/
├── backend/                 # FastAPI Backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   │   └── v1/
│   │   │       ├── auth.py          # Аутентификация
│   │   │       ├── chat.py          # Чат с AI
│   │   │       ├── gamification.py # Геймификация
│   │   │       ├── quiz.py          # Квизы
│   │   │       ├── analytics.py     # Аналитика HR
│   │   │       └── learning.py     # Обучение
│   │   ├── core/           # Ядро приложения
│   │   │   ├── config.py    # Конфигурация
│   │   │   ├── database.py # БД подключение
│   │   │   ├── security.py # JWT, пароли
│   │   │   └── dependencies.py # Зависимости
│   │   ├── models/         # SQLAlchemy модели
│   │   │   ├── user.py
│   │   │   ├── conversation.py
│   │   │   ├── gamification.py
│   │   │   ├── quiz.py
│   │   │   ├── learning.py
│   │   │   └── analytics.py
│   │   ├── schemas/         # Pydantic схемы
│   │   │   ├── user.py
│   │   │   ├── conversation.py
│   │   │   ├── gamification.py
│   │   │   ├── quiz.py
│   │   │   └── analytics.py
│   │   ├── services/        # Бизнес-логика
│   │   │   ├── ai_service.py        # DeepSeek AI
│   │   │   ├── gamification_service.py
│   │   │   └── analytics_service.py
│   │   └── main.py          # Точка входа
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── init_db.py          # Инициализация БД
│   └── .env.example
│
├── frontend/                # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/     # React компоненты
│   │   │   ├── Layout.js
│   │   │   ├── PrivateRoute.js
│   │   │   └── HRRoute.js
│   │   ├── pages/          # Страницы
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Dashboard.js
│   │   │   ├── Chat.js
│   │   │   ├── Profile.js
│   │   │   ├── Quizzes.js
│   │   │   ├── Learning.js
│   │   │   └── HRDashboard.js
│   │   ├── store/          # State management
│   │   │   └── authStore.js
│   │   ├── utils/          # Утилиты
│   │   │   └── api.js      # API клиент
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   ├── Dockerfile
│   └── tailwind.config.js
│
├── docs/                   # Документация
│   ├── architecture.md
│   ├── database_schema.md
│   ├── api_endpoints.md
│   ├── ai_prompts.md
│   ├── gamification_logic.md
│   ├── deployment.md
│   ├── INTEGRATION_GUIDE.md
│   ├── QUICK_START.md
│   └── SUMMARY.md
│
├── docker-compose.yml      # Оркестрация сервисов
├── .gitignore
├── README.md
└── PROJECT_STRUCTURE.md   # Этот файл

```

## 🔑 Ключевые компоненты

### Backend (FastAPI)

#### API Endpoints
- `/api/v1/auth/*` - Аутентификация (регистрация, вход, refresh)
- `/api/v1/chat/*` - Чат с AI-ботом
- `/api/v1/gamification/*` - XP, уровни, бейджи
- `/api/v1/quizzes/*` - Квизы по регламентам
- `/api/v1/learning/*` - Материалы обучения
- `/api/v1/analytics/*` - Аналитика для HR

#### Сервисы
- **AIService**: Интеграция с DeepSeek, обработка сообщений, промпты
- **GamificationService**: XP, уровни, бейджи, серии
- **AnalyticsService**: Риск увольнения, настроение, HR аналитика

#### Модели БД
- `users` - Сотрудники
- `conversations`, `messages` - Диалоги с AI
- `user_xp`, `user_badges` - Геймификация
- `quizzes`, `quiz_questions`, `quiz_results` - Квизы
- `learning_content`, `user_learning_progress` - Обучение
- `mood_tracking`, `risk_analytics` - Аналитика

### Frontend (React)

#### Страницы
- **Login/Register** - Аутентификация
- **Dashboard** - Главная с статистикой
- **Chat** - Интерфейс общения с AI
- **Profile** - Профиль, прогресс, бейджи
- **Quizzes** - Список и прохождение квизов
- **Learning** - Материалы обучения
- **HRDashboard** - Аналитика для HR

#### State Management
- Zustand для управления состоянием аутентификации
- LocalStorage для persistence
- React Query для кэширования API запросов (можно добавить)

## 🔄 Потоки данных

### Чат с AI
1. User → Frontend (сообщение)
2. Frontend → Backend API (`/chat/message`)
3. Backend → AIService
4. AIService → DeepSeek API
5. DeepSeek → AIService (ответ)
6. AIService → Backend (обработка, XP, настроение)
7. Backend → Frontend (ответ + статистика)
8. Frontend → User (отображение)

### Геймификация
1. Действие пользователя (сообщение, квиз, обучение)
2. GamificationService вычисляет XP
3. Обновление уровня, проверка бейджей
4. Сохранение в БД
5. Возврат обновленной статистики

### Аналитика HR
1. Периодический расчет рисков (можно через Celery)
2. AnalyticsService собирает данные
3. Анонимизация через хеширование
4. Сохранение в `risk_analytics`
5. HR запрашивает через `/analytics/hr/dashboard`
6. Агрегированные данные без персональной информации

## 🗄️ База данных

PostgreSQL с таблицами:
- Пользователи и аутентификация
- Диалоги и сообщения
- Геймификация (XP, бейджи)
- Квизы и результаты
- Материалы обучения
- Аналитика (настроение, риски)

См. `docs/database_schema.md` для детальной схемы.

## 🤖 AI Integration

DeepSeek API используется для:
- Генерации ответов на сообщения пользователей
- Адаптации под контекст (психология/обучение/карьера)
- Эмпатичного общения
- Объяснения сложных регламентов

См. `docs/ai_prompts.md` для деталей промптов.

## 🎮 Геймификация

Система включает:
- XP за активность
- Уровни (1-50)
- Бейджи за достижения
- Серии дней активности
- Квизы с наградами

См. `docs/gamification_logic.md` для формул и логики.

## 📊 Аналитика

HR получает:
- Анонимную аналитику по департаментам
- Риск увольнения сотрудников
- Среднее настроение команды
- Статистику обучения
- Топ активных департаментов

Без раскрытия личности сотрудников.

## 🚀 Развёртывание

Docker Compose включает:
- PostgreSQL
- Redis
- Backend (FastAPI)
- Frontend (React)

См. `docs/deployment.md` для инструкций.

## 🔐 Безопасность

- JWT аутентификация
- Хеширование паролей (bcrypt)
- Анонимизация данных для аналитики
- CORS настройки
- Валидация входных данных (Pydantic)

## 📈 Масштабирование

План масштабирования:
1. MVP: Один backend, одна БД
2. Рост: Несколько backend инстансов, read replicas
3. Масштаб: Микросервисы, message queue
4. Enterprise: Kubernetes, multi-region

См. `docs/deployment.md` для деталей.

