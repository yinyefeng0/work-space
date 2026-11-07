@echo off
chcp 65001 >nul
cd /d "%~dp0"
python "%~dp0storage_bench.py" %*
if errorlevel 1 echo 测速未正常完成，请查看上面的错误信息。
pause
