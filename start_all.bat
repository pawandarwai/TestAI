@echo off
title TestAI Orchestrator
echo ==========================================================
echo Starting TestAI: AI-Powered Electronic Tongue and Safety App
echo ==========================================================
echo.

echo [1/2] Launching FastAPI Backend on http://localhost:8000 ...
start "TestAI Backend (Port 8000)" cmd /k "cd /d %~dp0backend && python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"

echo [2/2] Launching Vite React Frontend on http://localhost:5173 ...
start "TestAI Frontend (Port 5173)" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ==========================================================
echo Deployment successful!
echo Access the application in your browser:
echo Web Dashboard:  http://localhost:5173
echo API Docs:       http://localhost:8000/docs
echo ==========================================================
