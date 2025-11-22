@echo off
echo ========================================
echo   Bereke Mentor - Запуск без Docker
echo ========================================
echo.

echo [1/4] Проверка зависимостей...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python не установлен!
    echo Скачайте с https://www.python.org/downloads/
    pause
    exit /b 1
)

node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js не установлен!
    echo Скачайте с https://nodejs.org/
    pause
    exit /b 1
)

echo Python и Node.js установлены ✓
echo.

echo [2/4] Запуск Backend...
echo Откройте НОВЫЙ терминал для Frontend после запуска Backend!
echo.
start "Bereke Mentor Backend" cmd /k "cd backend && start.bat"

timeout /t 3 /nobreak >nul

echo [3/4] Запуск Frontend...
start "Bereke Mentor Frontend" cmd /k "cd frontend && start.bat"

echo.
echo [4/4] Готово!
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Откройте http://localhost:3000 в браузере
echo.
pause

