@echo off
echo Starting Bereke Mentor Backend...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Create .env if not exists
if not exist ".env" (
    echo Creating .env file...
    (
        echo # Database - используем SQLite для простоты
        echo DATABASE_URL=sqlite+aiosqlite:///./bereke_mentor.db
        echo.
        echo POSTGRES_USER=bereke_user
        echo POSTGRES_PASSWORD=bereke_pass
        echo POSTGRES_DB=bereke_mentor
        echo.
        echo # JWT
        echo SECRET_KEY=bereke-secret-key-change-in-production-use-strong-random-key
        echo ALGORITHM=HS256
        echo ACCESS_TOKEN_EXPIRE_MINUTES=30
        echo REFRESH_TOKEN_EXPIRE_DAYS=7
        echo.
        echo # DeepSeek AI
        echo DEEPSEEK_API_KEY=sk-b78cada5a61c42188e095daf0ce76c5f
        echo DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions
        echo DEEPSEEK_MODEL=deepseek-chat
        echo.
        echo # Redis
        echo REDIS_URL=redis://localhost:6379/0
        echo.
        echo # App
        echo ENVIRONMENT=development
        echo CORS_ORIGINS=http://localhost:3000,http://localhost:3001
        echo LOG_LEVEL=INFO
    ) > .env
    echo .env file created
)

REM Initialize database
echo Initializing database...
python init_db.py

REM Start server
echo.
echo Starting FastAPI server on http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause

