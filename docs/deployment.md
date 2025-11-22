# Инструкции по развёртыванию Bereke Mentor

## Требования

- Docker 20.10+
- Docker Compose 2.0+
- Минимум 4GB RAM
- 10GB свободного места на диске

## Быстрый старт

### 1. Клонирование и настройка

```bash
# Клонировать репозиторий
git clone <repo-url>
cd BerekeTask

# Создать .env файл для backend (опционально, значения по умолчанию в docker-compose.yml)
cp backend/.env.example backend/.env
# Отредактировать backend/.env при необходимости
```

### 2. Запуск через Docker Compose

```bash
# Запустить все сервисы
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Остановка
docker-compose down

# Остановка с удалением volumes
docker-compose down -v
```

### 3. Инициализация базы данных

```bash
# Запустить скрипт инициализации
docker-compose exec backend python init_db.py
```

### 4. Доступ к приложению

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## Конфигурация

### Переменные окружения

Основные переменные в `docker-compose.yml`:

- `DEEPSEEK_API_KEY` - API ключ DeepSeek
- `SECRET_KEY` - Секретный ключ для JWT (изменить в продакшене!)
- `DATABASE_URL` - URL подключения к PostgreSQL
- `CORS_ORIGINS` - Разрешенные origins для CORS

### Настройка для продакшена

1. Изменить `SECRET_KEY` на сильный случайный ключ
2. Настроить `CORS_ORIGINS` на домены продакшена
3. Использовать внешнюю БД PostgreSQL
4. Настроить SSL/TLS
5. Добавить rate limiting
6. Настроить мониторинг и логирование

## Масштабирование

### Горизонтальное масштабирование Backend

```yaml
# В docker-compose.yml добавить:
backend:
  deploy:
    replicas: 3
```

Или использовать внешний load balancer (nginx, traefik).

### Оптимизация базы данных

1. Настроить connection pooling
2. Добавить индексы (см. `docs/database_schema.md`)
3. Настроить репликацию для чтения
4. Регулярные бэкапы

### Кэширование

Redis уже настроен в docker-compose. Можно использовать для:
- Кэширования частых запросов
- Сессий пользователей
- Rate limiting
- Очередей задач (Celery)

## Мониторинг

### Логи

```bash
# Все сервисы
docker-compose logs -f

# Только backend
docker-compose logs -f backend

# Только frontend
docker-compose logs -f frontend
```

### Health checks

- Backend: `GET http://localhost:8000/health`
- PostgreSQL: автоматический health check в docker-compose
- Redis: автоматический health check в docker-compose

## Бэкапы

### База данных

```bash
# Создать бэкап
docker-compose exec postgres pg_dump -U bereke_user bereke_mentor > backup.sql

# Восстановить
docker-compose exec -T postgres psql -U bereke_user bereke_mentor < backup.sql
```

## Troubleshooting

### Проблемы с подключением к БД

```bash
# Проверить статус PostgreSQL
docker-compose ps postgres

# Проверить логи
docker-compose logs postgres
```

### Проблемы с API

```bash
# Проверить доступность API
curl http://localhost:8000/health

# Проверить логи backend
docker-compose logs backend
```

### Очистка и перезапуск

```bash
# Остановить и удалить контейнеры
docker-compose down

# Удалить volumes (БД будет очищена!)
docker-compose down -v

# Пересобрать образы
docker-compose build --no-cache

# Запустить заново
docker-compose up -d
```

## План масштабирования

### Этап 1: MVP (текущий)
- Один backend сервер
- Одна БД PostgreSQL
- Базовое кэширование Redis

### Этап 2: Рост (100-1000 пользователей)
- Несколько backend инстансов за load balancer
- Read replicas для PostgreSQL
- Расширенное кэширование
- CDN для статики frontend

### Этап 3: Масштаб (1000+ пользователей)
- Микросервисная архитектура
- Отдельные сервисы для AI, аналитики, геймификации
- Message queue (RabbitMQ/Kafka)
- Горизонтальное масштабирование БД
- Мониторинг (Prometheus, Grafana)
- Логирование (ELK stack)

### Этап 4: Enterprise
- Kubernetes оркестрация
- Service mesh (Istio)
- Multi-region deployment
- Disaster recovery
- Advanced security (WAF, DDoS protection)

