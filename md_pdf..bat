@echo off
setlocal
cd /d "%~dp0" || exit /b 1
"C:\Python313\python.exe" -B "%~dp0publica.py" %*
exit /b %errorlevel%
