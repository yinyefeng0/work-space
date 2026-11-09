@echo off
cd /d "%~dp0"
call "%~dp0Run-Python.cmd" "%~dp0check_deployment.py"
pause
