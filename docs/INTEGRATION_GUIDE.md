# Руководство по интеграции с корпоративными системами

## Моки интеграций

В текущей версии реализованы моки для интеграций с корпоративными системами. Ниже описаны реальные интеграции, которые можно реализовать.

## 1. Интеграция с HR системой

### Получение данных о сотрудниках

```python
# backend/app/services/hr_integration.py
class HRIntegrationService:
    async def get_employee_data(self, employee_id: str):
        # Мок реализации
        return {
            "employee_id": employee_id,
            "department": "Розничный банкинг",
            "position": "Специалист",
            "hire_date": "2023-01-15",
            "manager": "Иванов И.И.",
            "performance_score": 4.5
        }
    
    # Реальная интеграция через API
    async def get_employee_data_real(self, employee_id: str):
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{HR_SYSTEM_URL}/api/employees/{employee_id}",
                headers={"Authorization": f"Bearer {HR_API_KEY}"}
            )
            return response.json()
```

### Синхронизация данных

- Автоматическая синхронизация при входе пользователя
- Обновление департамента и должности
- Проверка статуса сотрудника (активен/уволен)

## 2. Интеграция с системой обучения (LMS)

### Импорт материалов обучения

```python
class LMSIntegrationService:
    async def import_learning_content(self):
        # Получить материалы из LMS
        # Создать/обновить в базе Bereke Mentor
        pass
    
    async def sync_quiz_results(self, user_id: str):
        # Синхронизировать результаты тестов
        pass
```

### Экспорт прогресса

- Отправка данных о прогрессе обучения в LMS
- Интеграция с системой сертификации
- Учет пройденных курсов

## 3. Интеграция с системой уведомлений

### Email уведомления

```python
class NotificationService:
    async def send_email(self, to: str, subject: str, body: str):
        # Интеграция с корпоративным email сервисом
        # Использовать SendGrid, Mailgun, или внутренний SMTP
        pass
    
    async def send_daily_digest(self, user_id: str):
        # Ежедневная сводка активности
        pass
```

### Push уведомления

- Уведомления о новых материалах
- Напоминания о квизах
- Уведомления о достижениях

## 4. Интеграция с аналитическими системами

### Экспорт данных в BI системы

```python
class AnalyticsExportService:
    async def export_to_powerbi(self):
        # Экспорт агрегированных данных для Power BI
        pass
    
    async def export_to_tableau(self):
        # Экспорт для Tableau
        pass
```

### Метрики для экспорта

- Активность пользователей (анонимная)
- Прогресс обучения по департаментам
- Тренды настроения
- Риски увольнения

## 5. Интеграция с системой Single Sign-On (SSO)

### OAuth2 / SAML интеграция

```python
# Использовать библиотеки:
# - python-social-auth
# - authlib для OAuth2
# - python3-saml для SAML

class SSOIntegration:
    async def authenticate_via_sso(self, token: str):
        # Проверка токена через корпоративный SSO
        # Создание/обновление пользователя в системе
        pass
```

## 6. Интеграция с системой документооборота

### Импорт регламентов

```python
class DocumentIntegrationService:
    async def import_regulations(self):
        # Импорт банковских регламентов из системы документооборота
        # Автоматическое создание квизов и материалов обучения
        pass
```

## 7. Webhook для внешних систем

### Отправка событий

```python
# backend/app/services/webhook_service.py
class WebhookService:
    async def send_webhook(self, event: str, data: dict):
        # Отправка webhook при важных событиях
        # - Новый высокий риск увольнения
        # - Достижение важного уровня
        # - Завершение обучения
        pass
```

## Реализация реальных интеграций

### Шаг 1: Настройка переменных окружения

Добавить в `backend/.env`:

```env
# HR System
HR_SYSTEM_URL=https://hr.bereke.kz
HR_API_KEY=your-api-key

# LMS
LMS_URL=https://lms.bereke.kz
LMS_API_KEY=your-api-key

# Email
SMTP_HOST=smtp.bereke.kz
SMTP_PORT=587
SMTP_USER=mentor@bereke.kz
SMTP_PASSWORD=password

# SSO
SSO_PROVIDER_URL=https://sso.bereke.kz
SSO_CLIENT_ID=bereke-mentor
SSO_CLIENT_SECRET=secret
```

### Шаг 2: Создание сервисов интеграции

Создать файлы в `backend/app/services/integrations/`:
- `hr_service.py`
- `lms_service.py`
- `notification_service.py`
- `sso_service.py`

### Шаг 3: Добавление задач Celery

Для асинхронных интеграций использовать Celery:

```python
# backend/app/tasks/integrations.py
from celery import shared_task

@shared_task
def sync_employee_data():
    # Синхронизация данных сотрудников
    pass

@shared_task
def export_analytics():
    # Экспорт аналитики
    pass
```

### Шаг 4: Тестирование

Создать тесты для интеграций:

```python
# backend/tests/test_integrations.py
async def test_hr_integration():
    # Тест интеграции с HR системой
    pass
```

## Безопасность интеграций

1. **API Keys**: Хранить в секретах, не коммитить в репозиторий
2. **Rate Limiting**: Ограничить частоту запросов к внешним API
3. **Retry Logic**: Повторные попытки при сбоях
4. **Error Handling**: Корректная обработка ошибок
5. **Logging**: Логирование всех интеграционных запросов
6. **Monitoring**: Мониторинг здоровья интеграций

## План внедрения

### Фаза 1: Базовые интеграции
- SSO для единого входа
- Email уведомления
- Базовая синхронизация с HR

### Фаза 2: Расширенные интеграции
- Интеграция с LMS
- Экспорт в BI системы
- Webhook для событий

### Фаза 3: Автоматизация
- Автоматический импорт материалов
- Автоматическая синхронизация данных
- Интеллектуальные уведомления

