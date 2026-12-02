@echo off
REM ── DkZ JARVIS · EXE-Bau (erzeugt dist\JARVIS.exe) ───────────
title DkZ JARVIS - Build
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (echo [FEHLER] Python fehlt. & pause & exit /b 1)

if not exist ".venv" python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt pyinstaller
python -m playwright install chromium >nul 2>nul

echo Baue JARVIS.exe ...
pyinstaller --noconfirm jarvis.spec

echo.
echo ============================================
echo  Fertig: dist\JARVIS.exe
echo  Doppelklick startet Jarvis und fragt nach
echo  dem Anthropic-API-Key.
echo ============================================
pause
