# Исправление ошибки CORS_ORIGINS

## Проблема
Ошибка при парсинге `CORS_ORIGINS` из .env файла:
```
pydantic_settings.sources.SettingsError: error parsing value for field "CORS_ORIGINS"
```

## Решение
Изменен подход к хранению и парсингу `CORS_ORIGINS`:

1. **В config.py**: `CORS_ORIGINS` теперь хранится как `str` вместо `List[str]`
2. **Добавлен метод** `get_cors_origins()` для парсинга строки в список
3. **В main.py** используется `settings.get_cors_origins()` вместо прямого доступа

## Что нужно сделать

Если у вас уже есть `.env` файл с ошибкой:

1. Удалите старый `.env` файл в папке `backend`
2. Запустите `backend\start.bat` снова - он создаст новый правильный `.env`

Или вручную создайте `backend/.env` с содержимым:
```
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

Формат поддерживает:
- Строку с запятыми: `http://localhost:3000,http://localhost:3001`
- JSON массив: `["http://localhost:3000","http://localhost:3001"]`

## Теперь можно запустить

```powershell
cd backend
.\start.bat
```

Ошибка должна исчезнуть!

