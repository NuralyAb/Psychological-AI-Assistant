# Схема базы данных PostgreSQL

## ER Diagram

```
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│    users     │────────▶│conversations │────────▶│   messages   │
└──────────────┘         └──────────────┘         └──────────────┘
      │                          │
      │                          │
      ├──────────────┐           │
      │              │           │
┌─────▼──────┐  ┌───▼────────┐  │
│user_xp     │  │user_badges │  │
└────────────┘  └────────────┘  │
      │                          │
      │                    ┌─────▼────────┐
      │                    │quiz_results  │
      │                    └──────────────┘
      │
┌─────▼──────────┐
│mood_tracking   │
└────────────────┘

┌──────────────┐         ┌──────────────┐
│   quizzes    │────────▶│quiz_questions│
└──────────────┘         └──────────────┘

┌──────────────┐
│learning_content│
└──────────────┘
```

## Таблицы

### users
Хранит информацию о сотрудниках банка.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Уникальный ID пользователя |
| email | VARCHAR(255) | UNIQUE, NOT NULL | Email сотрудника |
| password_hash | VARCHAR(255) | NOT NULL | Хеш пароля (bcrypt) |
| full_name | VARCHAR(255) | NOT NULL | Полное имя |
| department | VARCHAR(100) | | Департамент |
| position | VARCHAR(100) | | Должность |
| hire_date | DATE | | Дата найма |
| role | VARCHAR(50) | DEFAULT 'employee' | Роль: employee, hr, admin |
| is_active | BOOLEAN | DEFAULT true | Активен ли аккаунт |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |
| updated_at | TIMESTAMP | DEFAULT NOW() | Дата обновления |

### conversations
Диалоги пользователей с AI-ботом.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID диалога |
| user_id | UUID | FK → users.id | Пользователь |
| title | VARCHAR(255) | | Название диалога (авто) |
| context_type | VARCHAR(50) | | Тип: psychology, learning, career |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |
| updated_at | TIMESTAMP | DEFAULT NOW() | Дата обновления |

### messages
Сообщения в диалогах.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID сообщения |
| conversation_id | UUID | FK → conversations.id | Диалог |
| role | VARCHAR(20) | NOT NULL | user или assistant |
| content | TEXT | NOT NULL | Текст сообщения |
| mood_score | FLOAT | | Оценка настроения (-1 to 1) |
| intent | VARCHAR(50) | | Классификация намерения |
| xp_awarded | INTEGER | DEFAULT 0 | Начисленные XP |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |

### user_xp
Система опыта и уровней.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID записи |
| user_id | UUID | FK → users.id, UNIQUE | Пользователь |
| total_xp | INTEGER | DEFAULT 0 | Общий опыт |
| current_level | INTEGER | DEFAULT 1 | Текущий уровень |
| streak_days | INTEGER | DEFAULT 0 | Дней подряд |
| last_active_date | DATE | | Последняя активность |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |
| updated_at | TIMESTAMP | DEFAULT NOW() | Дата обновления |

### user_badges
Бейджи пользователей.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID записи |
| user_id | UUID | FK → users.id | Пользователь |
| badge_type | VARCHAR(50) | NOT NULL | Тип бейджа |
| badge_name | VARCHAR(100) | NOT NULL | Название |
| earned_at | TIMESTAMP | DEFAULT NOW() | Дата получения |

### quizzes
Квизы по банковским регламентам.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID квиза |
| title | VARCHAR(255) | NOT NULL | Название |
| description | TEXT | | Описание |
| topic | VARCHAR(100) | | Тема (KYC, AML, etc.) |
| difficulty | VARCHAR(20) | | easy, medium, hard |
| xp_reward | INTEGER | DEFAULT 50 | Награда XP |
| is_active | BOOLEAN | DEFAULT true | Активен |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |

### quiz_questions
Вопросы квизов.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID вопроса |
| quiz_id | UUID | FK → quizzes.id | Квиз |
| question_text | TEXT | NOT NULL | Текст вопроса |
| options | JSONB | NOT NULL | Варианты ответов |
| correct_answer | INTEGER | NOT NULL | Индекс правильного ответа |
| explanation | TEXT | | Объяснение |
| order | INTEGER | | Порядок |

### quiz_results
Результаты прохождения квизов.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID результата |
| user_id | UUID | FK → users.id | Пользователь |
| quiz_id | UUID | FK → quizzes.id | Квиз |
| score | FLOAT | NOT NULL | Процент правильных |
| total_questions | INTEGER | NOT NULL | Всего вопросов |
| correct_answers | INTEGER | NOT NULL | Правильных |
| time_spent_seconds | INTEGER | | Время прохождения |
| completed_at | TIMESTAMP | DEFAULT NOW() | Дата завершения |

### mood_tracking
Трекинг настроения (анонимный для аналитики).

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID записи |
| user_id | UUID | FK → users.id | Пользователь |
| mood_score | FLOAT | NOT NULL | -1 (плохо) to 1 (хорошо) |
| sentiment | VARCHAR(50) | | positive, neutral, negative |
| factors | JSONB | | Факторы настроения |
| is_anonymous | BOOLEAN | DEFAULT true | Для аналитики |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата |

### learning_content
Контент для обучения.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID контента |
| title | VARCHAR(255) | NOT NULL | Заголовок |
| content | TEXT | NOT NULL | Содержание |
| content_type | VARCHAR(50) | | article, video, regulation |
| topic | VARCHAR(100) | | Тема |
| difficulty | VARCHAR(20) | | Уровень сложности |
| xp_reward | INTEGER | DEFAULT 0 | Награда за изучение |
| is_active | BOOLEAN | DEFAULT true | Активен |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата создания |

### user_learning_progress
Прогресс изучения контента.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID записи |
| user_id | UUID | FK → users.id | Пользователь |
| content_id | UUID | FK → learning_content.id | Контент |
| progress_percent | INTEGER | DEFAULT 0 | Прогресс % |
| completed_at | TIMESTAMP | | Дата завершения |
| created_at | TIMESTAMP | DEFAULT NOW() | Дата начала |

### risk_analytics
Аналитика риска увольнения (анонимная).

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | ID записи |
| user_id_hash | VARCHAR(64) | | Хеш ID для анонимности |
| department | VARCHAR(100) | | Департамент |
| risk_score | FLOAT | NOT NULL | 0-1 риск увольнения |
| factors | JSONB | | Факторы риска |
| calculated_at | TIMESTAMP | DEFAULT NOW() | Дата расчета |

## Индексы

```sql
CREATE INDEX idx_messages_conversation ON messages(conversation_id, created_at);
CREATE INDEX idx_messages_user ON messages(conversation_id) WHERE role = 'user';
CREATE INDEX idx_user_xp_user ON user_xp(user_id);
CREATE INDEX idx_quiz_results_user ON quiz_results(user_id, completed_at);
CREATE INDEX idx_mood_tracking_user_date ON mood_tracking(user_id, created_at);
CREATE INDEX idx_risk_analytics_dept ON risk_analytics(department, calculated_at);
```

