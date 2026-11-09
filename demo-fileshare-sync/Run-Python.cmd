@echo off
python.exe -c "import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 goto run_python
py.exe -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 goto run_launcher
echo Python 3.7 or newer was not found. Please install Python or add it to PATH.
exit /b 1
:run_python
python.exe %*
exit /b %errorlevel%
:run_launcher
py.exe -3 %*
exit /b %errorlevel%
