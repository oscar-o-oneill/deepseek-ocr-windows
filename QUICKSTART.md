# Quick Start Guide - DeepSeek-OCR on Windows

Get up and running with DeepSeek-OCR on your Windows PC with RTX 3090 in 5 minutes!

## Prerequisites Checklist

Before starting, ensure you have:

- [ ] **Windows 10 or 11** (64-bit)
- [ ] **Python 3.10+** installed ([Download](https://www.python.org/downloads/))
  - Make sure "Add Python to PATH" was checked during installation
- [ ] **NVIDIA GPU Driver** installed ([Download](https://www.nvidia.com/drivers))
- [ ] **~10 GB free disk space**
- [ ] **Internet connection** (for downloading model and dependencies)

## 5-Minute Setup

### Step 1: Download This Project (30 seconds)

```batch
# Option A: Using Git
git clone <your-repo-url> deepseek-ocr
cd deepseek-ocr

# Option B: Download and extract ZIP
# Then open Command Prompt in the extracted folder
```

### Step 2: Install Dependencies (2-3 minutes)

**Choose one method:**

**Method A - Automatic (Recommended):**
```batch
setup.bat
```

**Method B - Python Script:**
```batch
python setup.py
```

**Method C - Manual:**
```batch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt
```

### Step 3: Download Model (2-3 minutes)

**Using Git LFS (Recommended):**
```batch
# Install Git LFS from: https://git-lfs.github.com/
git lfs install
git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model
```

**Manual Download:**
1. Visit https://huggingface.co/deepseek-ai/DeepSeek-OCR/tree/main
2. Click each file and download (or use the download arrow in top right)
3. Save all files to `DeepSeek-OCR-model` folder

### Step 4: Verify Installation (10 seconds)

```batch
python deepseek_ocr.py --check-cuda
```

You should see:
```
CUDA available: True
GPU 0: NVIDIA GeForce RTX 3090
```

If CUDA is not available, see [Troubleshooting](#troubleshooting) below.

### Step 5: Run Your First OCR! (1 minute)

```batch
# Download test image
python deepseek_ocr.py --download-test

# Run OCR
python deepseek_ocr.py test_image.jpeg
```

**Expected output:**
```
Model loaded in 25.43 seconds
OCR completed in 45.21 seconds

Results saved to: ./output/ocr_result.txt
```

Check `output/ocr_result.txt` for the extracted text!

## What's Next?

### Process Your Own Images

```batch
# Basic usage
python deepseek_ocr.py your_image.jpg

# High quality (slower, more accurate)
python deepseek_ocr.py your_image.jpg --quality high

# Extract to markdown
python deepseek_ocr.py document.jpg --mode markdown

# Specify output location
python deepseek_ocr.py image.jpg --output C:\Results
```

### Common Use Cases

**1. Screenshot OCR**
```batch
python deepseek_ocr.py screenshot.png
```

**2. Document Scanning**
```batch
python deepseek_ocr.py scan.jpg --mode markdown --quality high
```

**3. Batch Processing Multiple Images**
```batch
# Create process_all.bat:
for %%f in (.\images\*.jpg) do python deepseek_ocr.py "%%f"
```

**4. Get Text with Bounding Boxes**
```batch
python deepseek_ocr.py image.jpg --mode grounding
```

### View All Options

```batch
python deepseek_ocr.py --help
```

## Troubleshooting

### CUDA Not Available

**Check if nvidia-smi works:**
```batch
nvidia-smi
```

If this fails:
1. Install/reinstall NVIDIA GPU driver from https://www.nvidia.com/drivers
2. Reboot your PC
3. Try again

**If nvidia-smi works but CUDA still not available:**
```batch
# Reinstall PyTorch with CUDA support
pip uninstall torch torchvision torchaudio
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

### Model Not Found

```batch
# Verify model directory exists and has files
dir DeepSeek-OCR-model

# Should show: config.json, *.py files, *.safetensors file
```

If missing, re-download the model (see Step 3).

### Out of Memory

**Reduce quality:**
```batch
python deepseek_ocr.py image.jpg --quality small
```

**Close other GPU apps:**
- Close Chrome/browser tabs
- Close games
- Close other ML applications

**Check GPU memory:**
```batch
nvidia-smi
```

### Python Not Found

**Check Python installation:**
```batch
python --version
```

If this fails:
1. Reinstall Python from https://www.python.org/downloads/
2. **Important:** Check "Add Python to PATH" during installation
3. Reopen Command Prompt
4. Try again

### Slow Performance

**Verify GPU is being used:**
```batch
python deepseek_ocr.py --check-cuda
```

**During OCR, check GPU usage:**
```batch
# In another terminal:
nvidia-smi

# Should show high GPU utilization (>80%)
```

**Use faster quality setting:**
```batch
python deepseek_ocr.py image.jpg --quality small
```

## Performance Expectations

**RTX 3090 Performance (typical):**
- Model loading: 20-30 seconds (first time only)
- Small image (640×640): 15-25 seconds
- Medium image (1024×1024): 30-45 seconds
- Large image (1280×1280): 45-70 seconds
- High quality (dynamic): 60-90 seconds

**Other GPUs:**
- RTX 3080: Similar to 3090
- RTX 3060: 1.5-2x slower
- GTX 1660 Ti: 2-3x slower
- CPU only: 10-20x slower (not recommended)

## File Locations

After running OCR, files are saved to `./output/` by default:

- `ocr_result.txt` - Extracted text
- `result.mmd` - Structured output
- `result_with_boxes.jpg` - Annotated image (in grounding mode)
- `images/` - Processing intermediates

## Tips for Best Results

1. **Image Quality:**
   - Use clear, well-lit images
   - Avoid blurry or low-resolution images
   - Straighten rotated text if possible

2. **Performance:**
   - Use `--quality small` for quick tests
   - Use `--quality high` only when accuracy matters
   - Close unnecessary applications

3. **Modes:**
   - Use `free` mode for general text extraction (default)
   - Use `markdown` mode for structured documents
   - Use `grounding` mode if you need text locations

4. **Batch Processing:**
   - Process multiple images with a batch script
   - Use lower quality setting for faster processing
   - Monitor GPU temperature during long runs

## Need More Help?

- **Full documentation:** See [README.md](README.md)
- **DeepSeek-OCR issues:** https://github.com/deepseek-ai/DeepSeek-OCR/issues
- **PyTorch CUDA help:** https://pytorch.org/get-started/locally/

---

**Ready to go?** Start with:
```batch
python deepseek_ocr.py --download-test
python deepseek_ocr.py test_image.jpeg
```

Enjoy your GPU-accelerated OCR! 🚀
