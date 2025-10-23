# DeepSeek-OCR for Windows with CUDA Support

**High-performance OCR on Windows using NVIDIA GPUs (RTX 3090 and other CUDA-capable cards)**

This is an adapted version of [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) optimized for Windows with CUDA support, featuring a simple command-line interface.

## Features

- ✅ **Native Windows support** - Runs directly on Windows (no WSL required)
- ✅ **NVIDIA GPU acceleration** - Optimized for RTX 3090 and other CUDA GPUs
- ✅ **Simple CLI interface** - Easy to use command-line tool
- ✅ **Multiple OCR modes** - Free text, Markdown, with bounding boxes, or detailed description
- ✅ **Flexible quality settings** - From fast to high-accuracy processing
- ✅ **Docker/Container support** - Can also run in containers if preferred

## Quick Start

### Prerequisites

- **Windows 10/11** (64-bit)
- **Python 3.10 or later** ([Download](https://www.python.org/downloads/))
- **NVIDIA GPU** with CUDA support (tested on RTX 3090, works with GTX 1060 and newer)
- **NVIDIA GPU Driver** ([Download](https://www.nvidia.com/drivers))
- **Git** (optional, for downloading model) ([Download](https://git-scm.com/))
- **~8-10 GB free GPU memory** (for the model)
- **~10 GB free disk space** (for model and dependencies)

### Installation

#### Option 1: Quick Start (Recommended - Uses Hugging Face Cache)

This is the simplest method - the model is automatically cached by Hugging Face:

```batch
# 1. Clone or download this repository
git clone <your-repo-url> deepseek-ocr-windows
cd deepseek-ocr-windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install Hugging Face CLI and download model (~6.7 GB)
pip install -U "huggingface_hub[cli]"

# On Windows, use the full path to hf.exe:
C:\Users\YOUR_USERNAME\AppData\Roaming\Python\Python313\Scripts\hf.exe download deepseek-ai/DeepSeek-OCR

# Or add Scripts to PATH and use: hf download deepseek-ai/DeepSeek-OCR
```

**Note:** The model will be cached in `C:\Users\YOUR_USERNAME\.cache\huggingface\hub\` and the script will automatically use it. No need to manually organize model files!

#### Option 2: Automatic Setup Script

```batch
# 1. Clone or download this repository
cd deepseek-ocr-windows

# 2. Run setup script (installs dependencies and checks environment)
python setup.py
```

**Note:** You'll still need to download the model using the `hf download` command above after running setup.

#### Option 3: Manual Setup (Advanced)

**1. Install Python Dependencies**
```batch
# Upgrade pip
python -m pip install --upgrade pip

# Install PyTorch with CUDA 12.1 support (for RTX 3090)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install other dependencies
pip install -r requirements.txt
```

**2. Download DeepSeek-OCR Model**

**Recommended - Using Hugging Face CLI:**
```batch
pip install -U "huggingface_hub[cli]"
hf download deepseek-ai/DeepSeek-OCR
```

**Alternative - Using Git LFS (if you prefer local directory):**
```batch
# Install Git LFS from: https://git-lfs.github.com/
git lfs install
git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model
```

**How it works:**
- By default, the script uses the Hugging Face model ID `deepseek-ai/DeepSeek-OCR`
- If you downloaded using `hf download`, the model is automatically loaded from HF cache
- If you cloned to `./DeepSeek-OCR-model/`, that local directory will be used instead
- Both methods work seamlessly!

### Verify Installation

```batch
# Check CUDA availability
python deepseek_ocr.py --check-cuda
```

Expected output:
```
======================================================================
CUDA Status Check
======================================================================
PyTorch version: 2.x.x+cu121
CUDA available: True
CUDA version: 12.1
GPU count: 1
  GPU 0: NVIDIA GeForce RTX 3090
    Compute Capability: 8.6
    Total Memory: 24.00 GB
```

### How Model Loading Works

The script automatically handles model loading in a smart way:

1. **First checks** for local directory `./DeepSeek-OCR-model/`
   - If found, uses it directly

2. **Otherwise** uses Hugging Face model ID `deepseek-ai/DeepSeek-OCR`
   - Automatically loads from HF cache at `C:\Users\YOUR_USERNAME\.cache\huggingface\hub\`
   - If not in cache, will download automatically (requires internet)

**This means:**
- ✅ No need to manually copy model files
- ✅ Model is shared across all HF-based projects
- ✅ Can still use local directory if you prefer
- ✅ Works offline once cached

When you run the script, you'll see:
```
Local model not found, will use Hugging Face model ID
(Will automatically use cached model if available)
```
or
```
Using local model from: DeepSeek-OCR-model
```

## Usage

### Basic Usage

```batch
# Process an image with default settings
python deepseek_ocr.py image.jpg
```

### Download and Test with Example Image

```batch
# Download test image
python deepseek_ocr.py --download-test

# Run OCR on test image
python deepseek_ocr.py test_image.jpeg
```

### Advanced Usage

```batch
# Specify output directory
python deepseek_ocr.py image.jpg --output ./my_results

# Use markdown mode for document processing
python deepseek_ocr.py document.jpg --mode markdown

# High quality processing (slower but more accurate)
python deepseek_ocr.py image.jpg --quality high

# Fast processing (lower quality)
python deepseek_ocr.py image.jpg --quality small

# Get bounding boxes for text detection
python deepseek_ocr.py image.jpg --mode grounding
```

### All Options

```batch
python deepseek_ocr.py --help
```

**OCR Modes:**
- `free` - Clean text output (best for general OCR) - **DEFAULT**
- `markdown` - Structured markdown output (best for documents)
- `grounding` - Text with bounding boxes (best for UI/annotation)
- `detailed` - Image description (not for OCR)

**Quality Settings:**
- `tiny` - 512×512 (fast, lower accuracy)
- `small` - 640×640 (balanced)
- `base` - 1024×1024 (good accuracy) - **DEFAULT**
- `large` - 1280×1280 (higher accuracy, slower)
- `high` - Dynamic cropping (best accuracy, slowest)

## Performance

**Test Environment:**
- GPU: NVIDIA RTX 3090 (24GB VRAM)
- Image: 3503×1668 pixels (Financial Times article)
- Quality: Gundam (dynamic cropping, best quality)
- Mode: Free OCR

**Actual Results:**
- Model loading: ~7.5 seconds
- OCR processing: ~39 seconds
- Total time: ~47 seconds
- GPU memory usage: ~6-8 GB
- Vision tokens: 921 (from image size 3503×1668)
- Output tokens: 947
- Compression ratio: 1.03

**Tips for Better Performance:**
- First run is slower due to model loading - subsequent runs are faster
- Use `--quality small` or `--quality tiny` for faster processing (~2x faster)
- Close other GPU-intensive applications for best performance
- Use `--quality gundam` (default) for best accuracy
- The RTX 3090 handles this model very well - excellent performance!

## Output Files

After processing, you'll find these files in the output directory (default: `./output/`):

- `ocr_result.txt` - Extracted text in plain text format
- `result.mmd` - Structured output (markdown or coordinates)
- `result_with_boxes.jpg` - Annotated image with bounding boxes (in grounding mode)
- `images/` - Intermediate processing images

## Docker/Container Support

If you prefer to run in a container:

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM nvidia/cuda:12.1.0-cudnn8-runtime-ubuntu22.04

# Install Python and dependencies
RUN apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    git \
    git-lfs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy files
COPY requirements.txt .
COPY deepseek_ocr.py .

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Download model (or mount as volume)
RUN git lfs install && \
    git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model

ENTRYPOINT ["python3", "deepseek_ocr.py"]
```

Build and run:
```batch
# Build image
docker build -t deepseek-ocr-windows .

# Run with GPU support
docker run --gpus all -v "%cd%\input:/input" -v "%cd%\output:/output" ^
    deepseek-ocr-windows /input/image.jpg --output /output
```

### Using WSL2 with CUDA

If you have WSL2 with CUDA support:

```bash
# In WSL2 terminal
cd /mnt/c/path/to/deepseek-ocr-windows
python3 setup.py
python3 deepseek_ocr.py image.jpg
```

## Troubleshooting

### CUDA Not Available

**Problem:** `CUDA available: False`

**Solutions:**
1. **Check GPU Driver:**
   ```batch
   nvidia-smi
   ```
   If this fails, reinstall NVIDIA drivers from https://www.nvidia.com/drivers

2. **Reinstall PyTorch with CUDA:**
   ```batch
   pip uninstall torch torchvision torchaudio
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
   ```

3. **Check CUDA Toolkit:**
   - Download from: https://developer.nvidia.com/cuda-downloads
   - Install CUDA 11.8 or 12.1 (recommended for RTX 3090)

### Out of Memory Error

**Problem:** `CUDA out of memory`

**Solutions:**
1. **Reduce quality setting:**
   ```batch
   python deepseek_ocr.py image.jpg --quality small
   ```

2. **Close other GPU applications** (browsers, games, other ML apps)

3. **Process smaller images** or resize large images before processing

4. **Use CPU mode** (very slow):
   ```batch
   set CUDA_VISIBLE_DEVICES=
   python deepseek_ocr.py image.jpg
   ```

### Model Not Found

**Problem:** `ERROR: Model not found` or `Unrecognized model` error

**Solution 1 - Download using Hugging Face CLI (Recommended):**
```batch
# Install HF CLI
pip install -U "huggingface_hub[cli]"

# Download model (will be cached automatically)
# Use full path on Windows:
C:\Users\YOUR_USERNAME\AppData\Roaming\Python\Python313\Scripts\hf.exe download deepseek-ai/DeepSeek-OCR

# Or if Scripts is in PATH:
hf download deepseek-ai/DeepSeek-OCR
```

The model will be cached at: `C:\Users\YOUR_USERNAME\.cache\huggingface\hub\models--deepseek-ai--DeepSeek-OCR\`

**Solution 2 - Clone to local directory (Alternative):**
```batch
git lfs install
git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model
```

**Verify model is accessible:**
```batch
python deepseek_ocr.py --check-cuda
# Should show "Using local model from..." or "Using Hugging Face model ID..."
```

### Slow Performance

**Problem:** OCR takes very long

**Solutions:**
1. **Verify GPU is being used:**
   ```batch
   python deepseek_ocr.py --check-cuda
   ```

2. **Use faster quality setting:**
   ```batch
   python deepseek_ocr.py image.jpg --quality small
   ```

3. **Check GPU utilization:**
   ```batch
   nvidia-smi
   ```
   GPU should show high utilization during processing

### Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:** Reinstall dependencies:
```batch
pip install -r requirements.txt --force-reinstall
```

## Technical Details

### System Requirements

**Minimum:**
- GPU: NVIDIA GTX 1060 (6GB VRAM) or equivalent
- RAM: 8 GB
- Disk: 10 GB free
- Python: 3.10+
- CUDA: 11.8 or later

**Recommended:**
- GPU: NVIDIA RTX 3060 or better (RTX 3090 tested)
- RAM: 16 GB
- Disk: 20 GB free (SSD recommended)
- Python: 3.11 or 3.12
- CUDA: 12.1

### GPU Compatibility

DeepSeek-OCR works with NVIDIA GPUs having **CUDA Compute Capability 6.0 or higher**:

| GPU Series | Compute Capability | Status |
|------------|-------------------|--------|
| RTX 40xx (4090, 4080) | 8.9 | ✅ Excellent |
| RTX 30xx (3090, 3080) | 8.6 | ✅ Excellent |
| RTX 20xx (2080, 2070) | 7.5 | ✅ Good |
| GTX 16xx (1660 Ti) | 7.5 | ✅ Good |
| GTX 10xx (1080, 1070) | 6.1 | ✅ Works (slower) |
| GTX 9xx and older | <6.0 | ❌ Not supported |

**Check your GPU:**
```batch
python deepseek_ocr.py --check-cuda
```

### Dependencies

**Core Dependencies:**
- PyTorch 2.0+ with CUDA support
- Transformers 4.46.3
- Tokenizers 0.20.3

**Document Processing:**
- PyMuPDF (PDF support)
- img2pdf (image to PDF)
- Pillow (image processing)

**ML Utilities:**
- safetensors (model loading)
- accelerate (distributed/multi-GPU support)
- sentencepiece (tokenization)
- einops (tensor operations)

Full list in `requirements.txt`

### Model Information

- **Model Name:** DeepSeek-OCR
- **Model Size:** ~6.3 GB (safetensors format)
- **Architecture:** DeepSeek v2 with vision encoder
- **Input:** Images (JPEG, PNG, etc.)
- **Output:** Text, Markdown, or coordinates
- **License:** Check HuggingFace page for license details

## Project Structure

```
deepseek-ocr-windows/
├── deepseek_ocr.py          # Main CLI script ⭐
├── setup.py                  # Python setup script (cross-platform)
├── setup.bat                 # Windows batch setup script
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── .gitignore               # Git ignore rules
│
├── output/                   # OCR results (auto-created)
│   ├── ocr_result.txt
│   ├── result.mmd
│   ├── result_with_boxes.jpg
│   └── images/
│
└── examples/                 # Example images (optional)

Note: Model files are stored in Hugging Face cache:
  C:\Users\YOUR_USERNAME\.cache\huggingface\hub\models--deepseek-ai--DeepSeek-OCR\

  (You can also use a local DeepSeek-OCR-model/ directory if preferred)
```

## Examples

### Example 1: Extract Text from Screenshot

```batch
python deepseek_ocr.py screenshot.png
```

Output (`output/ocr_result.txt`):
```
Application Settings
User Preferences
- Enable notifications
- Dark mode
- Auto-save every 5 minutes
```

### Example 2: Convert Document to Markdown

```batch
python deepseek_ocr.py document.jpg --mode markdown --quality high
```

Output (`output/result.mmd`):
```markdown
## Meeting Notes

**Date:** January 15, 2025

### Attendees
- Alice Johnson
- Bob Smith

### Action Items
1. Review proposal
2. Schedule follow-up
```

### Example 3: Batch Processing

Create a batch script `process_all.bat`:
```batch
@echo off
for %%f in (.\images\*.jpg) do (
    echo Processing %%f
    python deepseek_ocr.py "%%f" --output ".\results\%%~nf"
)
```

## Comparison with Original Version

**Original (simonw's ARM64 version):**
- Platform: ARM64 Linux with NVIDIA GB10
- CUDA: 13.0
- Challenge: sm_121 support required PyTorch 2.9.0+cu130
- Environment: Docker container

**This Windows Version:**
- Platform: Windows x64 with NVIDIA RTX 3090
- CUDA: 11.8 or 12.1 (more common)
- Advantage: RTX 3090 (sm_86) is well-supported by standard PyTorch
- Environment: Native Windows or Docker/WSL2

**Key Improvements:**
- ✅ Windows-native support (no container required)
- ✅ Simpler setup (standard CUDA versions)
- ✅ Better GPU compatibility (sm_86 widely supported)
- ✅ Cross-platform Python scripts
- ✅ Both batch and Python setup options

## Credits and References

- **Original Work:** Based on code by Simon Willison ([Blog Post](https://simonwillison.net/2025/Oct/20/deepseek-ocr-claude-code/))
- **DeepSeek-OCR:** [GitHub](https://github.com/deepseek-ai/DeepSeek-OCR) | [HuggingFace](https://huggingface.co/deepseek-ai/DeepSeek-OCR)
- **Test Image:** https://static.simonwillison.net/static/2025/ft.jpeg

## License

This setup code is provided as-is for educational purposes.

For DeepSeek-OCR model license, see: https://huggingface.co/deepseek-ai/DeepSeek-OCR

## Support

For issues:
- **DeepSeek-OCR model:** https://github.com/deepseek-ai/DeepSeek-OCR/issues
- **PyTorch CUDA issues:** https://pytorch.org/get-started/locally/
- **This setup:** Open an issue in this repository

---

**Last Updated:** 2025-10-23
**Status:** ✅ Tested and working on Windows 11 with RTX 3090
**CUDA Version:** 12.1
**PyTorch Version:** 2.x+cu121
