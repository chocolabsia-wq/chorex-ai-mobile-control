@echo off
setlocal
set "DIR=%~dp0"
if exist "%DIR%chorex.py" (
    python "%DIR%chorex.py" %*
    exit /b %ERRORLEVEL%
)
python "%USERPROFILE%\.chorex\bin\chorex.py" %*
exit /b %ERRORLEVEL%
