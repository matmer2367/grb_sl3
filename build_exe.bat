@echo off
cd /d "%~dp0"
py build_exe.py
if errorlevel 1 (
    echo.
    echo Build fehlgeschlagen.
) else (
    echo.
    echo Build erfolgreich.
)
pause
