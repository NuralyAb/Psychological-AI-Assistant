# API Endpoints Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication

### Register
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@bereke.kz",
  "password": "password123",
  "full_name": "Иван Иванов",
  "department": "Розничный банкинг",
  "position": "Специалист",
  "hire_date": "2023-01-15"
}
```

### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@bereke.kz",
  "password": "password123"
}
```

Response:
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer",
  "user": { ... }
}
```

### Get Current User
```http
GET /api/v1/auth/me
Authorization: Bearer <access_token>
```

## Chat

### Get Conversations
```http
GET /api/v1/chat/conversations?limit=20
Authorization: Bearer <token>
```

### Create Conversation
```http
POST /api/v1/chat/conversations
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Психологическая поддержка",
  "context_type": "psychology"
}
```

### Send Message
```http
POST /api/v1/chat/message
Authorization: Bearer <token>
Content-Type: application/json

{
  "content": "Привет! Как дела?",
  "conversation_id": "uuid-optional"
}
```

Response:
```json
{
  "message": {
    "id": "...",
    "role": "assistant",
    "content": "Привет! Я Bereke Mentor...",
    "mood_score": 0.5,
    "xp_awarded": 5
  },
  "conversation": { ... },
  "user_xp": 150,
  "level_up": false
}
```

## Gamification

### Get User XP
```http
GET /api/v1/gamification/xp
Authorization: Bearer <token>
```

### Get User Badges
```http
GET /api/v1/gamification/badges
Authorization: Bearer <token>
```

### Get User Stats
```http
GET /api/v1/gamification/stats
Authorization: Bearer <token>
```

## Quizzes

### Get Quizzes
```http
GET /api/v1/quizzes?topic=KYC
Authorization: Bearer <token>
```

### Get Quiz
```http
GET /api/v1/quizzes/{quiz_id}
Authorization: Bearer <token>
```

### Submit Quiz
```http
POST /api/v1/quizzes/{quiz_id}/submit
Authorization: Bearer <token>
Content-Type: application/json

{
  "quiz_id": "uuid",
  "answers": {
    "question_id_1": 0,
    "question_id_2": 2
  }
}
```

## Learning

### Get Learning Content
```http
GET /api/v1/learning/content?topic=AML
Authorization: Bearer <token>
```

### Complete Learning Content
```http
POST /api/v1/learning/content/{content_id}/complete
Authorization: Bearer <token>
```

## Analytics (HR Only)

### HR Dashboard
```http
GET /api/v1/analytics/hr/dashboard
Authorization: Bearer <hr_token>
```

### Risk Analytics
```http
GET /api/v1/analytics/hr/risk?department=Розничный
Authorization: Bearer <hr_token>
```

