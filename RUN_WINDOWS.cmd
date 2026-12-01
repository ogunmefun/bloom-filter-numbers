@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    goto use_py
)
where python >nul 2>nul
if not errorlevel 1 (
    goto use_python
)
echo Python was not found. Ask the lab instructor for Python 3.12 or newer.
echo You do not need pip, Git, VS Code, or any extra packages.
echo Open START_HERE.md for alternatives and troubleshooting.
set "run_status=1"
goto finished
:use_py
py -3 run.py %*
set "run_status=%errorlevel%"
goto finished
:use_python
python run.py %*
set "run_status=%errorlevel%"
:finished
echo.
pause
exit /b %run_status%

