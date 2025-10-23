@echo off
REM Batch OCR Processing Script
REM This script processes all images in a folder using DeepSeek-OCR

echo ======================================================================
echo Batch OCR Processing with DeepSeek-OCR
echo ======================================================================
echo.

REM Configuration
set INPUT_FOLDER=.\images
set OUTPUT_BASE=.\batch_output
set QUALITY=base
set MODE=free

REM Check if input folder exists
if not exist "%INPUT_FOLDER%" (
    echo ERROR: Input folder not found: %INPUT_FOLDER%
    echo.
    echo Please create the folder and add images:
    echo   mkdir %INPUT_FOLDER%
    echo   (copy your images to %INPUT_FOLDER%)
    echo.
    pause
    exit /b 1
)

REM Create output folder
if not exist "%OUTPUT_BASE%" mkdir "%OUTPUT_BASE%"

REM Count images
set COUNT=0
for %%f in ("%INPUT_FOLDER%\*.jpg" "%INPUT_FOLDER%\*.jpeg" "%INPUT_FOLDER%\*.png") do set /a COUNT+=1

if %COUNT%==0 (
    echo ERROR: No images found in %INPUT_FOLDER%
    echo.
    echo Supported formats: .jpg, .jpeg, .png
    echo.
    pause
    exit /b 1
)

echo Found %COUNT% images to process
echo Input folder: %INPUT_FOLDER%
echo Output folder: %OUTPUT_BASE%
echo Quality: %QUALITY%
echo Mode: %MODE%
echo.
pause

REM Process each image
set PROCESSED=0
set FAILED=0

echo.
echo Starting batch processing...
echo.

for %%f in ("%INPUT_FOLDER%\*.jpg" "%INPUT_FOLDER%\*.jpeg" "%INPUT_FOLDER%\*.png") do (
    echo ======================================================================
    echo Processing: %%~nxf
    echo ======================================================================

    set OUTPUT_DIR=%OUTPUT_BASE%\%%~nf

    python deepseek_ocr.py "%%f" --output "%OUTPUT_BASE%\%%~nf" --quality %QUALITY% --mode %MODE%

    if errorlevel 1 (
        echo FAILED: %%~nxf
        set /a FAILED+=1
    ) else (
        echo SUCCESS: %%~nxf
        set /a PROCESSED+=1
    )
    echo.
)

REM Summary
echo.
echo ======================================================================
echo Batch Processing Complete
echo ======================================================================
echo Total images: %COUNT%
echo Successfully processed: %PROCESSED%
echo Failed: %FAILED%
echo.
echo Results saved to: %OUTPUT_BASE%\
echo.
pause
