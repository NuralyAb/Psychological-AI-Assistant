@echo off
echo Starting Bereke Mentor Frontend...
echo.

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

REM Create .env if not exists
if not exist ".env" (
    echo Creating .env file...
    echo REACT_APP_API_URL=http://localhost:8000 > .env
    echo .env file created
)

REM Start dev server
echo.
echo Starting React dev server on http://localhost:3000
echo.
call npm start

pause

