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

if /i "%~1"=="site" (
    "%PY%" books\build\sitegen.py
    goto done
)

echo [1/3] Updating site navigation ...
"%PY%" books\build\sitegen.py
if errorlevel 1 (
    echo [ERROR] sitegen failed.
    pause
    exit /b 1
)

if "%~1"=="" (
    echo [2/3] Building all six volumes ...
    "%PY%" "%KIT%\build_all.py" --only compbasics --write --workers 3
) else (
    echo [2/3] Building volume: %~1 ...
    "%PY%" "%KIT%\build_all.py" --only compbasics --book %~1 --write
)
if errorlevel 1 (
    echo [ERROR] PDF build failed. See messages above.
    pause
    exit /b 1
)

echo [3/3] Adding PDF metadata ...
"%PY%" books\build\stamp_meta.py
if errorlevel 1 (
    echo [ERROR] PDF metadata step failed.
    pause
    exit /b 1
)

:done
echo.
echo Done. PDFs are in output\, site entry is index.html.
pause
