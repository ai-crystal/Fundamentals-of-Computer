@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set "KIT=E:\Study\_bookkit"
if not exist "%KIT%\build_all.py" (
    echo [ERROR] _bookkit not found: %KIT%
    echo Please check the path in build.bat.
    pause
    exit /b 1
)

set "PY=python"
where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.10+ and add it to PATH.
    pause
    exit /b 1
)

if /i "%~1"=="site" goto site
if "%~1"=="" (
    echo [1/2] Building all six volumes ...
    "%PY%" "%KIT%\build_all.py" --only compbasics --write --workers 3
) else (
    echo [1/2] Building volume: %~1 ...
    "%PY%" "%KIT%\build_all.py" --only compbasics --book %~1 --write
)
if errorlevel 1 (
    echo [ERROR] PDF build failed. See messages above.
    pause
    exit /b 1
)

:site
echo [2/2] Updating site navigation ...
"%PY%" books\build\sitegen.py
if errorlevel 1 (
    echo [ERROR] sitegen failed.
    pause
    exit /b 1
)

echo.
echo Done. PDFs are in output\, site entry is index.html.
pause
