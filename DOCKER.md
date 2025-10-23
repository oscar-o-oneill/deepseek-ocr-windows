# Running DeepSeek-OCR in Docker on Windows

This guide explains how to run DeepSeek-OCR in a Docker container on Windows with NVIDIA GPU support.

## Why Use Docker?

**Advantages:**
- ✅ Isolated environment (no conflicts with other Python installations)
- ✅ Easy cleanup (just remove container)
- ✅ Reproducible setup
- ✅ Same environment across different machines

**Disadvantages:**
- ❌ More complex setup
- ❌ Requires Docker Desktop and WSL2
- ❌ Slightly slower than native

**Recommendation:** Use Docker if you're familiar with it or want isolation. Otherwise, native Windows setup is simpler.

## Prerequisites

### 1. Install WSL2

WSL2 is required for Docker Desktop on Windows.

```powershell
# In PowerShell (as Administrator)
wsl --install
```

Reboot if prompted.

### 2. Install Docker Desktop

Download and install from: https://www.docker.com/products/docker-desktop/

**Important Settings:**
1. Enable "Use WSL2 based engine"
2. Enable "Expose daemon on tcp://localhost:2375 without TLS" (optional, for advanced use)

### 3. Install NVIDIA Container Toolkit

This allows Docker to access your GPU.

**In WSL2 Ubuntu terminal:**
```bash
# Add NVIDIA package repository
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | \
    sudo tee /etc/apt/sources.list.d/nvidia-docker.list

# Install nvidia-container-toolkit
sudo apt-get update
sudo apt-get install -y nvidia-container-toolkit

# Restart Docker
sudo systemctl restart docker
```

**Or in Windows with Docker Desktop:**

The latest Docker Desktop includes NVIDIA GPU support automatically on Windows 11.

### 4. Verify GPU Access

```bash
docker run --rm --gpus all nvidia/cuda:12.1.0-base-ubuntu22.04 nvidia-smi
```

You should see your GPU information.

## Quick Start with Docker

### Option 1: Using Pre-built Image (Not Available Yet)

```batch
REM Pull image (when available)
docker pull your-registry/deepseek-ocr:latest

REM Run OCR
docker run --gpus all ^
    -v C:\path\to\images:/input ^
    -v C:\path\to\output:/output ^
    -v C:\path\to\DeepSeek-OCR-model:/app/DeepSeek-OCR-model ^
    deepseek-ocr python3 deepseek_ocr.py /input/image.jpg --output /output
```

### Option 2: Build Image Yourself

**1. Build the image:**
```batch
cd deepseek-ocr-windows
docker build -t deepseek-ocr .
```

This takes 5-10 minutes.

**2. Download the model (on Windows):**
```batch
git lfs install
git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model
```

**3. Run OCR:**
```batch
docker run --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "%cd%\input:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr python3 deepseek_ocr.py /input/image.jpg --output /output
```

## Docker Compose (Recommended)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  deepseek-ocr:
    build: .
    image: deepseek-ocr
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=all
    volumes:
      - ./DeepSeek-OCR-model:/app/DeepSeek-OCR-model
      - ./input:/input
      - ./output:/output
    command: python3 deepseek_ocr.py /input/test.jpg --output /output
```

**Run:**
```batch
# Build
docker-compose build

# Run
docker-compose up
```

## Usage Examples

### Process Single Image

```batch
docker run --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "C:\Users\You\Pictures:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr python3 deepseek_ocr.py /input/photo.jpg --output /output
```

### High Quality Processing

```batch
docker run --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "C:\Documents:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr python3 deepseek_ocr.py /input/document.jpg ^
        --output /output --mode markdown --quality high
```

### Batch Processing

```batch
docker run --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "C:\Batch\Images:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr bash -c "for f in /input/*.jpg; do python3 deepseek_ocr.py \"$f\" --output \"/output/$(basename $f .jpg)\"; done"
```

### Interactive Shell

```batch
docker run -it --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "%cd%\input:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr bash
```

Then inside container:
```bash
# Check CUDA
python3 deepseek_ocr.py --check-cuda

# Process image
python3 deepseek_ocr.py /input/image.jpg
```

## Docker on WSL2

If you prefer working directly in WSL2:

**1. Install Docker in WSL2:**
```bash
# In WSL2 Ubuntu terminal
sudo apt-get update
sudo apt-get install -y docker.io
sudo usermod -aG docker $USER
```

**2. Clone and setup:**
```bash
git clone <your-repo> deepseek-ocr
cd deepseek-ocr
docker build -t deepseek-ocr .
```

**3. Run:**
```bash
docker run --gpus all \
    -v $(pwd)/DeepSeek-OCR-model:/app/DeepSeek-OCR-model \
    -v $(pwd)/input:/input \
    -v $(pwd)/output:/output \
    deepseek-ocr python3 deepseek_ocr.py /input/image.jpg
```

## Troubleshooting

### GPU Not Available in Container

**Check:**
```batch
docker run --rm --gpus all nvidia/cuda:12.1.0-base-ubuntu22.04 nvidia-smi
```

**If this fails:**
1. Install/update NVIDIA drivers on Windows
2. Install NVIDIA Container Toolkit (see prerequisites)
3. Restart Docker Desktop
4. Try again

### Permission Denied on Volume Mounts

**On Windows:**
- Make sure Docker Desktop has access to the drive
- Check Docker Desktop → Settings → Resources → File Sharing

**On WSL2:**
```bash
sudo chown -R $USER:$USER ./output
```

### Model Not Found

**Verify model is mounted:**
```batch
docker run --rm ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    deepseek-ocr ls -la /app/DeepSeek-OCR-model
```

Should show model files. If empty, check:
1. Model was downloaded to correct location
2. Volume path is correct (use absolute paths)

### Out of Memory

**Reduce quality or try CPU:**
```batch
docker run --gpus all ^
    -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model" ^
    -v "%cd%\input:/input" ^
    -v "%cd%\output:/output" ^
    deepseek-ocr python3 deepseek_ocr.py /input/image.jpg --quality small
```

### Container Exits Immediately

**Check logs:**
```batch
docker logs <container_id>
```

**Or run with interactive mode to see errors:**
```batch
docker run -it --gpus all ... deepseek-ocr bash
```

## Performance Comparison

**Native Windows vs Docker:**

| Aspect | Native Windows | Docker |
|--------|---------------|---------|
| First-time setup | ⭐⭐⭐⭐ Easy | ⭐⭐⭐ Moderate |
| Processing speed | 100% | 95-98% |
| Memory overhead | Low | +500MB-1GB |
| Isolation | None | Complete |
| Cleanup | Manual | Easy (remove container) |

**Recommendation:** Use native Windows unless you need isolation or are already using Docker.

## Advanced: Building Smaller Images

The default Dockerfile includes full CUDA runtime (~3GB base). For smaller images:

**Create `Dockerfile.slim`:**
```dockerfile
FROM python:3.10-slim

# Install only runtime libraries (no CUDA toolkit)
RUN apt-get update && apt-get install -y \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copy CUDA libraries from your host or use nvidia/cuda runtime
# ... (rest of setup)
```

This reduces image size from ~5GB to ~2GB but requires more setup.

## Tips

1. **Mount model as read-only:**
   ```batch
   -v "%cd%\DeepSeek-OCR-model:/app/DeepSeek-OCR-model:ro"
   ```

2. **Use .dockerignore:**
   Create `.dockerignore`:
   ```
   DeepSeek-OCR-model/
   output/
   input/
   *.pyc
   __pycache__/
   ```

3. **Multi-stage build for smaller images:**
   See advanced Dockerfile examples online

4. **GPU memory allocation:**
   Docker uses GPU memory efficiently, no special config needed

## Resources

- **Docker Desktop:** https://www.docker.com/products/docker-desktop/
- **NVIDIA Container Toolkit:** https://github.com/NVIDIA/nvidia-docker
- **Docker GPU Support:** https://docs.docker.com/config/containers/resource_constraints/#gpu
- **WSL2:** https://docs.microsoft.com/en-us/windows/wsl/install

---

**Still prefer native?** See [QUICKSTART.md](QUICKSTART.md) for native Windows setup.
