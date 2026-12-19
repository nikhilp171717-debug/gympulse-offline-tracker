@echo off
title GymPulse Offline App Launcher
set "APP_DIR=%~dp0"
set "URL=http://localhost:8080/"

echo Starting GymPulse local offline server...
start "GymPulse Server" /min python "%APP_DIR%serve_app.py"
timeout /t 1 /nobreak >nul

REM Launch in standalone app window (zero browser bars) via Edge or Chrome
if exist "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" (
    start "" "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" --app=%URL%
) else if exist "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe" (
    start "" "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe" --app=%URL%
) else if exist "%ProgramFiles%\Google\Chrome\Application\chrome.exe" (
    start "" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" --app=%URL%
) else (
    start "" "%URL%"
)

exit /b 0
