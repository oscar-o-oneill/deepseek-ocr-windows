# DeepSeek-OCR Dockerfile for Windows with CUDA Support
# Based on NVIDIA CUDA runtime image

FROM nvidia/cuda:12.1.0-cudnn8-runtime-ubuntu22.04

# Avoid interactive prompts during build
ENV DEBIAN_FRONTEND=noninteractive

# Install Python and essential tools
RUN apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    git \
    git-lfs \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first (for better layer caching)
COPY requirements.txt .

# Upgrade pip
RUN python3 -m pip install --upgrade pip

# Install PyTorch with CUDA 12.1 support
RUN pip3 install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install other dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy application files
COPY deepseek_ocr.py .
COPY setup.py .

# Create directories for model and output
RUN mkdir -p /app/DeepSeek-OCR-model /app/output

# Set up Git LFS
RUN git lfs install

# Note: Model should be mounted as volume or downloaded at runtime
# to avoid including 6.3 GB in the image

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Default command shows help
CMD ["python3", "deepseek_ocr.py", "--help"]

# Example usage:
# Build: docker build -t deepseek-ocr .
# Run: docker run --gpus all -v C:\path\to\model:/app/DeepSeek-OCR-model -v C:\output:/app/output deepseek-ocr python3 deepseek_ocr.py /app/input/image.jpg
