@echo off
cd /d "%~dp0"
python.exe "%~dp0web_login_upload.py" --menu
if errorlevel 1 pause
