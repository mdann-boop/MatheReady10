@echo off
title Mathe Ready 10

echo Starte Backend...

start cmd /k "cd backend && call venv\Scripts\activate && uvicorn app.main:app --reload --port 8010"

timeout /t 5 >nul

echo Starte Frontend...

start cmd /k "cd frontend && npm run dev"

timeout /t 8 >nul

start http://localhost:3000

echo.
echo Mathe Ready 10 wurde gestartet!
pause