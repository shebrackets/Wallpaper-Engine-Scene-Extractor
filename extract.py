@echo off
:: ==============================================================================
:: Script Name: Wallpaper Engine Scene Extractor
:: Description: Extract and convert textures from .pkg files, and clean up residue
:: Author:      SheBrackets
:: ==============================================================================

setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ===========================================
echo === WALLPAPER ENGINE SCENE EXTRACTOR    ===
echo === Created by SheBrackets              ===
echo ===========================================
echo.

if not exist "RePKG.exe" (
    echo [ERROR] RePKG.exe not found in this folder.
    pause
    exit
)

:: Create the main extraction folder if it doesn't exist
if not exist ".\Extraction" mkdir ".\Extraction"

for /f "delims=" %%A in ('dir /b *.pkg') do (
    echo Processing: "%%A"
    
    :: Extract and convert textures directly into the Extraction folder
    RePKG.exe extract -t -s -o ".\Extraction" "%%A"
)

:: Cleanup: Enter the folder and delete non-image files
echo Cleaning up technical files...
pushd ".\Extraction"

for %%i in (*) do (
    set "keep=0"
    if /I "%%~xi"==".png" set "keep=1"
    if /I "%%~xi"==".jpg" set "keep=1"
    if /I "%%~xi"==".jpeg" set "keep=1"
    
    if !keep!==0 (
        del "%%i" /f /q
    )
)
popd

echo.
echo === DONE: ALL IMAGES ARE IN THE "Extraction" FOLDER ===
pause