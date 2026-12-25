@echo off
cd /d "%~dp0"
start "GBR SL3" cmd /K "py main.py & if errorlevel 1 (echo. & echo Programm mit Fehler beendet - Fenster bleibt offen.) else exit"
