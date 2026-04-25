@echo off
setlocal
cd /d "%~dp0"

set "VENV_DIR=.venv"
set "PYTHON_EXE="
set "PYTHON_ARGS="
set "PYTHON_VERSION="
set "PYTHON_VERSION_FILE=%TEMP%\cassava_python_version.txt"

if exist "%VENV_DIR%\Scripts\python.exe" (
  set "PYTHON_EXE=%VENV_DIR%\Scripts\python.exe"
) else (
  call :try_python_launcher 3.11
  if not defined PYTHON_EXE call :try_python_launcher 3.10
  if not defined PYTHON_EXE call :try_python_launcher 3.12
)

if not defined PYTHON_EXE (
  where python >nul 2>nul
  if not errorlevel 1 set "PYTHON_EXE=python"
)

if not defined PYTHON_EXE (
  echo [ERROR] Python was not found.
  echo Install Python 3.11 first, then run this script again.
  echo During installation, enable "Add Python to PATH".
  pause
  exit /b 1
)

if exist "%PYTHON_VERSION_FILE%" del "%PYTHON_VERSION_FILE%" >nul 2>nul
"%PYTHON_EXE%" %PYTHON_ARGS% -c "import sys; print(str(sys.version_info[0]) + '.' + str(sys.version_info[1]))" > "%PYTHON_VERSION_FILE%" 2>nul
if exist "%PYTHON_VERSION_FILE%" set /p PYTHON_VERSION=<"%PYTHON_VERSION_FILE%"
if exist "%PYTHON_VERSION_FILE%" del "%PYTHON_VERSION_FILE%" >nul 2>nul

if /I not "%PYTHON_VERSION%"=="3.10" if /I not "%PYTHON_VERSION%"=="3.11" if /I not "%PYTHON_VERSION%"=="3.12" (
  echo [ERROR] Unsupported Python version: %PYTHON_VERSION%
  echo This project should be installed with Python 3.10, 3.11, or 3.12 because TensorFlow is required.
  echo If you already created .venv with another Python version, delete .venv and run this script again.
  pause
  exit /b 1
)

if not exist "%VENV_DIR%\Scripts\python.exe" (
  echo Creating virtual environment...
  "%PYTHON_EXE%" %PYTHON_ARGS% -m venv "%VENV_DIR%"
  if errorlevel 1 (
    echo [ERROR] Failed to create the virtual environment.
    pause
    exit /b 1
  )
)

set "VENV_PYTHON=%VENV_DIR%\Scripts\python.exe"

echo Upgrading pip...
"%VENV_PYTHON%" -m pip install --upgrade pip
if errorlevel 1 (
  echo [ERROR] Failed to upgrade pip.
  pause
  exit /b 1
)

echo Installing application requirements...
"%VENV_PYTHON%" -m pip install -r requirements.txt
if errorlevel 1 (
  echo [ERROR] Failed to install dependencies.
  pause
  exit /b 1
)

echo.
echo Installation completed successfully.
echo Double-click start.bat to launch the app.
echo.
pause
endlocal

:try_python_launcher
where py >nul 2>nul
if errorlevel 1 goto :eof

py -%~1 --version >nul 2>nul
if errorlevel 1 goto :eof

set "PYTHON_EXE=py"
set "PYTHON_ARGS=-%~1"
goto :eof