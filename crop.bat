@echo off
setlocal
cd /d "%~dp0"

if "%~1"=="" (
    python crop_images.py
) else (
    python crop_images.py "%~1"
)
