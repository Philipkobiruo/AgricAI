@echo off
setlocal
cd /d "%~dp0"

set "PYTHON_EXE="
set "PYTHON_ARGS="
if exist ".venv\Scripts\python.exe" set "PYTHON_EXE=.venv\Scripts\python.exe"
if not defined PYTHON_EXE if exist "..\.venv\Scripts\python.exe" set "PYTHON_EXE=..\.venv\Scripts\python.exe"

if not defined PYTHON_EXE (
  where py >nul 2>nul
  if not errorlevel 1 (
    set "PYTHON_EXE=py"
    set "PYTHON_ARGS=-3"
  )
)

if not defined PYTHON_EXE (
  where python >nul 2>nul
  if not errorlevel 1 set "PYTHON_EXE=python"
)

if not defined PYTHON_EXE (
  echo [ERROR] Could not find a Python interpreter.
  echo Tried:
  echo   .venv\Scripts\python.exe
  echo   ..\.venv\Scripts\python.exe
  echo   py -3
  echo   python
  echo.
  echo Create a virtual environment and install dependencies, then run again:
  echo   py -3 -m venv .venv
  echo   .venv\Scripts\activate
  echo   pip install -r requirements.txt
  pause
  exit /b 1
)

echo Starting Cassava Leaf Disease Detection...
echo Using Python: %PYTHON_EXE%
echo.
echo App URL: http://127.0.0.1:5000
start "" http://127.0.0.1:5000
echo.
"%PYTHON_EXE%" %PYTHON_ARGS% app.py

if errorlevel 1 (
  echo.
  echo [ERROR] App stopped with an error.
  pause
)

endlocal
