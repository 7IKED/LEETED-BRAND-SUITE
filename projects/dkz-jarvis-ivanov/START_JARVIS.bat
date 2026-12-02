@echo off
REM ── DkZ JARVIS · Schnellstart (ohne EXE-Bau) ─────────────────
title DkZ JARVIS
cd /d "%~dp0"

echo ============================================
echo   DkZ JARVIS - Ivanov-Fusion - v1.01.2_05
echo ============================================
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo [FEHLER] Python nicht gefunden. Bitte Python 3.11+ installieren: https://python.org
  pause & exit /b 1
)

if not exist ".venv" (
  echo [1/3] Erstelle virtuelle Umgebung...
  python -m venv .venv
)
call .venv\Scripts\activate.bat

echo [2/3] Installiere Abhaengigkeiten (einmalig)...
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt
python -m playwright install chromium >nul 2>nul

echo [3/3] Starte Jarvis... (fragt beim ersten Mal nach dem API-Key)
python launcher.py

pause
