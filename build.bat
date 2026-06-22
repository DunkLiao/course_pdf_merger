@echo off
setlocal

cd /d "%~dp0"

set "VENV_DIR=%CD%\venv"
set "VENV_PY=%VENV_DIR%\Scripts\python.exe"

echo [1/4] Creating virtual environment: venv
if not exist "%VENV_PY%" (
    python -m venv "%VENV_DIR%"
    if errorlevel 1 goto :error
)

echo [2/4] Installing dependencies
"%VENV_PY%" -m pip install --upgrade pip
if errorlevel 1 goto :error
"%VENV_PY%" -m pip install -r requirements.txt
if errorlevel 1 goto :error
"%VENV_PY%" -m pip install -r requirements-dev.txt
if errorlevel 1 goto :error

echo [3/4] Building executable with PyInstaller
"%VENV_PY%" -m PyInstaller build.spec --clean --noconfirm
if errorlevel 1 goto :error

echo [4/4] Done
echo.
echo Executable: %CD%\dist\CoursePDFMerger.exe
echo.
goto :end

:error
echo.
echo Build failed.
exit /b 1

:end
endlocal
