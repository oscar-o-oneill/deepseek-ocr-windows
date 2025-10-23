@echo off
REM DeepSeek-OCR Setup Script for Windows
REM This script installs Python dependencies for DeepSeek-OCR

echo ======================================================================
echo DeepSeek-OCR Setup for Windows
echo ======================================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo.
    echo Please install Python 3.10 or later from:
    echo   https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python version:
python --version
echo.

REM Check for NVIDIA GPU
echo Checking for NVIDIA GPU...
nvidia-smi >nul 2>&1
if errorlevel 1 (
    echo WARNING: nvidia-smi not found. GPU acceleration may not be available.
    echo.
    echo To enable GPU support:
    echo   1. Install NVIDIA GPU drivers from https://www.nvidia.com/drivers
    echo   2. Install CUDA Toolkit from https://developer.nvidia.com/cuda-downloads
    echo.
    set HAS_GPU=0
) else (
    echo NVIDIA GPU detected!
    nvidia-smi
    echo.
    set HAS_GPU=1
)

echo.
echo ======================================================================
echo Installing Dependencies
echo ======================================================================
echo.
echo This will install:
echo   - PyTorch with CUDA support (if GPU available)
echo   - Transformers and tokenizers
echo   - Document processing libraries
echo   - All required dependencies
echo.
pause

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo WARNING: pip upgrade failed, continuing anyway...
)

REM Install PyTorch
echo.
echo ======================================================================
echo Installing PyTorch
echo ======================================================================
echo.

if %HAS_GPU%==1 (
    echo Installing PyTorch with CUDA support...
    echo This may take several minutes...
    python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
) else (
    echo Installing PyTorch (CPU only)...
    python -m pip install torch torchvision torchaudio
)

if errorlevel 1 (
    echo ERROR: PyTorch installation failed!
    pause
    exit /b 1
)

REM Install other dependencies
echo.
echo ======================================================================
echo Installing Other Dependencies
echo ======================================================================
echo.

python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Dependency installation failed!
    pause
    exit /b 1
)

REM Verify installation
echo.
echo ======================================================================
echo Verifying Installation
echo ======================================================================
echo.

python -c "import torch; print(f'PyTorch: {torch.__version__}'); print(f'CUDA available: {torch.cuda.is_available()}')"
if errorlevel 1 (
    echo WARNING: PyTorch verification failed
)

python -c "import transformers; print(f'Transformers: {transformers.__version__}')"
if errorlevel 1 (
    echo WARNING: Transformers verification failed
)

echo.
echo ======================================================================
echo Setup Complete!
echo ======================================================================
echo.
echo Next steps:
echo.
echo 1. Download the DeepSeek-OCR model (approximately 6.3 GB):
echo.
echo    Option A - Using Git LFS (recommended):
echo      git lfs install
echo      git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model
echo.
echo    Option B - Manual download:
echo      Visit: https://huggingface.co/deepseek-ai/DeepSeek-OCR
echo      Download all files to .\DeepSeek-OCR-model\
echo.
echo 2. Test CUDA availability:
echo    python deepseek_ocr.py --check-cuda
echo.
echo 3. Download test image:
echo    python deepseek_ocr.py --download-test
echo.
echo 4. Run OCR on test image:
echo    python deepseek_ocr.py test_image.jpeg
echo.
echo For help:
echo    python deepseek_ocr.py --help
echo.
pause
