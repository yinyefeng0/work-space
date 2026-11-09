@echo off
cd /d "%~dp0"
call "%~dp0Run-Python.cmd" "%~dp0web_login_upload.py" --menu
if errorlevel 1 pause
