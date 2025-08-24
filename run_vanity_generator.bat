@echo off
echo Starting Solana Vanity Address Generator...
echo.

REM Try to find Python in common locations
set PYTHON_CMD=

REM Check if python is in PATH
python --version >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON_CMD=python
    goto :found_python
)

REM Check if python3 is in PATH
python3 --version >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON_CMD=python3
    goto :found_python
)

REM Check common Python installation paths
if exist "C:\Python*\python.exe" (
    for /d %%i in (C:\Python*) do (
        if exist "%%i\python.exe" (
            set PYTHON_CMD="%%i\python.exe"
            goto :found_python
        )
    )
)

REM Check if Python is installed via Microsoft Store
if exist "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" (
    set PYTHON_CMD="%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe"
    goto :found_python
)

REM Check if Python is installed via py launcher
py --version >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON_CMD=py
    goto :found_python
)

echo Python was not found in common locations.
echo.
echo Please try one of these solutions:
echo 1. Install Python from https://www.python.org/downloads/
echo 2. Make sure Python is added to PATH during installation
echo 3. Use the Microsoft Store version
echo 4. Run manually: python vanity_generator.py
echo.
echo If Python is installed but not found, try running:
echo   python vanity_generator.py
echo   or
echo   python3 vanity_generator.py
echo   or
echo   py vanity_generator.py
echo.
pause
exit /b 1

:found_python
echo Found Python: %PYTHON_CMD%
echo.
%PYTHON_CMD% vanity_generator.py
echo.
pause
