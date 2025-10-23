#!/usr/bin/env python3
"""
Test script to verify DeepSeek-OCR setup on Windows
Run this after installation to check everything is working
"""

import sys
import subprocess

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(text)
    print("="*70)

def test_python():
    """Test Python version"""
    print_header("Python Version")
    print(f"Python {sys.version}")
    version_info = sys.version_info
    if version_info.major >= 3 and version_info.minor >= 10:
        print("✓ Python version OK (3.10+)")
        return True
    else:
        print("✗ Python version too old (need 3.10+)")
        return False

def test_torch():
    """Test PyTorch installation"""
    print_header("PyTorch Installation")
    try:
        import torch
        print(f"✓ PyTorch {torch.__version__} installed")
        return True
    except ImportError:
        print("✗ PyTorch not installed")
        print("  Install with: pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121")
        return False

def test_cuda():
    """Test CUDA availability"""
    print_header("CUDA Status")
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✓ CUDA is available")
            print(f"  CUDA version: {torch.version.cuda}")
            print(f"  Device count: {torch.cuda.device_count()}")
            for i in range(torch.cuda.device_count()):
                print(f"  GPU {i}: {torch.cuda.get_device_name(i)}")
                props = torch.cuda.get_device_properties(i)
                print(f"    Compute capability: {props.major}.{props.minor}")
                print(f"    Total memory: {props.total_memory / 1024**3:.2f} GB")
            return True
        else:
            print("⚠ CUDA not available - will run on CPU (very slow)")
            print()
            print("To fix:")
            print("  1. Install NVIDIA GPU driver: https://www.nvidia.com/drivers")
            print("  2. Reinstall PyTorch with CUDA:")
            print("     pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121")
            return False
    except ImportError:
        print("✗ PyTorch not installed")
        return False

def test_transformers():
    """Test Transformers library"""
    print_header("Transformers Library")
    try:
        import transformers
        print(f"✓ Transformers {transformers.__version__} installed")
        return True
    except ImportError:
        print("✗ Transformers not installed")
        print("  Install with: pip install transformers")
        return False

def test_other_deps():
    """Test other dependencies"""
    print_header("Other Dependencies")

    deps = [
        ('PIL', 'Pillow', 'pip install Pillow'),
        ('safetensors', 'SafeTensors', 'pip install safetensors'),
        ('accelerate', 'Accelerate', 'pip install accelerate'),
        ('einops', 'Einops', 'pip install einops'),
        ('fitz', 'PyMuPDF', 'pip install PyMuPDF'),
    ]

    all_ok = True
    for module, name, install_cmd in deps:
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} not installed")
            print(f"  Install with: {install_cmd}")
            all_ok = False

    return all_ok

def test_model():
    """Check if model is downloaded"""
    print_header("Model Files")
    import os
    from pathlib import Path

    model_path = Path('./DeepSeek-OCR-model')

    if not model_path.exists():
        print("✗ Model not found at ./DeepSeek-OCR-model/")
        print()
        print("Download the model:")
        print("  Option 1 - Git LFS:")
        print("    git lfs install")
        print("    git clone https://huggingface.co/deepseek-ai/DeepSeek-OCR DeepSeek-OCR-model")
        print()
        print("  Option 2 - Manual:")
        print("    Visit: https://huggingface.co/deepseek-ai/DeepSeek-OCR")
        print("    Download all files to ./DeepSeek-OCR-model/")
        return False

    # Check for required files
    required_files = ['config.json', 'modeling_deepseekocr.py']
    safetensors_files = list(model_path.glob('*.safetensors'))

    missing = []
    for f in required_files:
        if not (model_path / f).exists():
            missing.append(f)

    if missing or not safetensors_files:
        print("⚠ Model directory exists but missing files:")
        for f in missing:
            print(f"  ✗ {f}")
        if not safetensors_files:
            print(f"  ✗ *.safetensors file")
        return False

    print(f"✓ Model found at {model_path}")
    print(f"  ✓ config.json")
    print(f"  ✓ modeling files")
    print(f"  ✓ safetensors: {safetensors_files[0].name}")

    # Check model size
    total_size = sum(f.stat().st_size for f in model_path.rglob('*') if f.is_file())
    print(f"  Total size: {total_size / 1024**3:.2f} GB")

    return True

def test_nvidia_smi():
    """Test nvidia-smi command"""
    print_header("NVIDIA SMI")
    try:
        result = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✓ nvidia-smi working")
            print()
            print(result.stdout)
            return True
        else:
            print("⚠ nvidia-smi failed")
            return False
    except FileNotFoundError:
        print("⚠ nvidia-smi not found")
        print("  Install NVIDIA GPU driver: https://www.nvidia.com/drivers")
        return False
    except subprocess.TimeoutExpired:
        print("⚠ nvidia-smi timeout")
        return False

def main():
    """Run all tests"""
    print("="*70)
    print("DeepSeek-OCR Setup Test")
    print("="*70)
    print()
    print("This script checks if your setup is ready to run DeepSeek-OCR")

    results = []

    # Run tests
    results.append(("Python Version", test_python()))
    results.append(("PyTorch", test_torch()))
    results.append(("CUDA", test_cuda()))
    results.append(("Transformers", test_transformers()))
    results.append(("Other Dependencies", test_other_deps()))
    results.append(("NVIDIA SMI", test_nvidia_smi()))
    results.append(("Model Files", test_model()))

    # Summary
    print_header("Summary")

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:10} {name}")

    print()
    print(f"Tests passed: {passed}/{total}")
    print()

    if passed == total:
        print("="*70)
        print("✓ ALL TESTS PASSED - Setup is complete!")
        print("="*70)
        print()
        print("You're ready to run OCR!")
        print()
        print("Quick start:")
        print("  1. Download test image:")
        print("     python deepseek_ocr.py --download-test")
        print()
        print("  2. Run OCR:")
        print("     python deepseek_ocr.py test_image.jpeg")
        print()
        return 0
    else:
        print("="*70)
        print("⚠ SOME TESTS FAILED - Setup incomplete")
        print("="*70)
        print()
        print("Please fix the failed tests above before running OCR.")
        print()
        print("For help, see:")
        print("  - README.md (full documentation)")
        print("  - QUICKSTART.md (setup guide)")
        print()
        return 1

if __name__ == "__main__":
    sys.exit(main())
