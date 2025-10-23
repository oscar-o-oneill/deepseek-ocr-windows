#!/usr/bin/env python3
"""
DeepSeek-OCR Setup Script for Windows
Cross-platform Python setup script for installing dependencies
"""

import subprocess
import sys
import platform
import os

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n{'='*70}")
    print(f"{description}")
    print(f"{'='*70}")
    print(f"Running: {cmd}")
    print()

    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=False)
        print(f"✓ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} - FAILED")
        print(f"Error: {e}")
        return False

def check_cuda():
    """Check if CUDA is available on the system"""
    print("\n" + "="*70)
    print("Checking CUDA Installation")
    print("="*70)

    # Check for nvcc (CUDA compiler)
    try:
        result = subprocess.run(['nvcc', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ CUDA toolkit found:")
            print(result.stdout)
            return True
    except FileNotFoundError:
        pass

    # Check for nvidia-smi
    try:
        result = subprocess.run(['nvidia-smi'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ NVIDIA GPU detected:")
            print(result.stdout)
            return True
    except FileNotFoundError:
        pass

    print("⚠ CUDA not detected. You can still run on CPU (very slow).")
    print()
    print("To enable GPU acceleration:")
    print("  1. Install NVIDIA GPU drivers from: https://www.nvidia.com/drivers")
    print("  2. Install CUDA Toolkit from: https://developer.nvidia.com/cuda-downloads")
    print()

    return False

def detect_cuda_version():
    """Detect the installed CUDA version to recommend correct PyTorch"""
    try:
        result = subprocess.run(['nvcc', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            output = result.stdout
            # Parse CUDA version from output
            for line in output.split('\n'):
                if 'release' in line.lower():
                    # Example: "Cuda compilation tools, release 11.8, V11.8.89"
                    parts = line.split('release')
                    if len(parts) > 1:
                        version_str = parts[1].strip().split(',')[0].strip()
                        major_minor = '.'.join(version_str.split('.')[:2])
                        return major_minor
    except:
        pass

    return None

def recommend_pytorch_install():
    """Recommend the best PyTorch installation command"""
    print("\n" + "="*70)
    print("PyTorch Installation Recommendation")
    print("="*70)

    cuda_version = detect_cuda_version()

    if cuda_version:
        print(f"Detected CUDA version: {cuda_version}")

        # Map CUDA versions to PyTorch index URLs
        cuda_mappings = {
            '11.8': 'cu118',
            '12.1': 'cu121',
            '12.4': 'cu124',
            '12.6': 'cu126',
        }

        # Find closest match
        cu_version = cuda_mappings.get(cuda_version)

        if cu_version:
            print(f"Recommended: PyTorch with CUDA {cuda_version} support")
            print()
            print("Install command:")
            print(f"  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/{cu_version}")
        else:
            print("Using default PyTorch installation (should auto-detect CUDA)")
            print()
            print("Install command:")
            print("  pip install torch torchvision torchaudio")
    else:
        print("CUDA not detected - using CPU-only PyTorch")
        print()
        print("Install command:")
        print("  pip install torch torchvision torchaudio")

    print()

def main():
    print("="*70)
    print("DeepSeek-OCR Setup Script")
    print(f"Platform: {platform.system()} {platform.machine()}")
    print(f"Python: {sys.version}")
    print("="*70)

    # Check CUDA
    has_cuda = check_cuda()

    # Recommend PyTorch installation
    recommend_pytorch_install()

    # Ask user if they want to proceed
    print("\n" + "="*70)
    print("Ready to install dependencies")
    print("="*70)
    print()
    print("This will install:")
    print("  1. PyTorch with CUDA support (if available)")
    print("  2. Transformers and tokenizers")
    print("  3. Document processing libraries")
    print("  4. All required dependencies")
    print()

    response = input("Continue with installation? [y/N]: ").strip().lower()
    if response not in ['y', 'yes']:
        print("Installation cancelled.")
        return

    # Upgrade pip
    run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    )

    # Install PyTorch
    cuda_version = detect_cuda_version()
    if cuda_version and cuda_version in ['11.8', '12.1', '12.4']:
        cu_map = {'11.8': 'cu118', '12.1': 'cu121', '12.4': 'cu124'}
        cu_ver = cu_map[cuda_version]
        pytorch_cmd = f"{sys.executable} -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/{cu_ver}"
    else:
        pytorch_cmd = f"{sys.executable} -m pip install torch torchvision torchaudio"

    run_command(pytorch_cmd, "Installing PyTorch")

    # Install other requirements
    run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies from requirements.txt"
    )

    # Verify installation
    print("\n" + "="*70)
    print("Verifying Installation")
    print("="*70)

    try:
        import torch
        print(f"✓ PyTorch {torch.__version__}")
        print(f"  CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"  CUDA version: {torch.version.cuda}")
            print(f"  GPU: {torch.cuda.get_device_name(0)}")

        import transformers
        print(f"✓ Transformers {transformers.__version__}")

        import PIL
        print(f"✓ Pillow (PIL)")

        import safetensors
        print(f"✓ Safetensors")

        print("\n✓ All core dependencies installed successfully!")

    except ImportError as e:
        print(f"\n✗ Import error: {e}")
        print("Some dependencies may not have installed correctly.")
        return

    # Next steps
    print("\n" + "="*70)
    print("Setup Complete!")
    print("="*70)
    print()
    print("Next steps:")
    print()
    print("1. Download the DeepSeek-OCR model (~6.3 GB):")
    print("   Option A - Using Git LFS:")
    print("     git lfs install")
    print("     git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model")
    print()
    print("   Option B - Manual download:")
    print("     Visit: https://huggingface.co/deepseek-ai/DeepSeek-OCR")
    print("     Download all files to ./DeepSeek-OCR-model/")
    print()
    print("2. Test CUDA availability:")
    print("   python deepseek_ocr.py --check-cuda")
    print()
    print("3. Download test image:")
    print("   python deepseek_ocr.py --download-test")
    print()
    print("4. Run OCR on test image:")
    print("   python deepseek_ocr.py test_image.jpeg")
    print()
    print("For help:")
    print("   python deepseek_ocr.py --help")
    print()

if __name__ == "__main__":
    main()
