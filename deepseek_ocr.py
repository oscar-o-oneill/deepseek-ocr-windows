#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek-OCR CLI for Windows with CUDA Support
Optimized for RTX 3090 and other NVIDIA GPUs

Usage:
    python deepseek_ocr.py <image_path> [options]

Examples:
    python deepseek_ocr.py image.jpg
    python deepseek_ocr.py image.jpg --output ./results
    python deepseek_ocr.py image.jpg --mode markdown
    python deepseek_ocr.py image.jpg --quality high
"""

import torch
from transformers import AutoModel, AutoTokenizer
import os
import sys
import argparse
from pathlib import Path
import time
from urllib.request import urlretrieve

# Fix Windows console encoding issues
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def check_cuda_status():
    """Check CUDA availability and GPU information"""
    print("=" * 70)
    print("CUDA Status Check")
    print("=" * 70)

    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")

    if torch.cuda.is_available():
        print(f"CUDA version: {torch.version.cuda}")
        print(f"GPU count: {torch.cuda.device_count()}")
        for i in range(torch.cuda.device_count()):
            print(f"  GPU {i}: {torch.cuda.get_device_name(i)}")
            props = torch.cuda.get_device_properties(i)
            print(f"    Compute Capability: {props.major}.{props.minor}")
            print(f"    Total Memory: {props.total_memory / 1024**3:.2f} GB")
    else:
        print("WARNING: CUDA not available. Will use CPU (very slow).")
    print()

def download_test_image(output_path="test_image.jpeg"):
    """Download example image for testing"""
    url = "https://static.simonwillison.net/static/2025/ft.jpeg"
    print(f"Downloading test image from {url}...")
    try:
        urlretrieve(url, output_path)
        print(f"✓ Test image downloaded to: {output_path}")
        return output_path
    except Exception as e:
        print(f"✗ Failed to download test image: {e}")
        return None

def setup_model_files():
    """Check if model is available locally or in Hugging Face cache"""
    local_model_path = Path('./DeepSeek-OCR-model')

    # Check if local model exists
    if local_model_path.exists():
        print(f"Using local model from: {local_model_path}")
        return str(local_model_path)

    # Check if model is in Hugging Face cache
    # When model_path is a HF model ID, it will automatically use the cache
    print("Local model not found, will use Hugging Face model ID")
    print("(Will automatically use cached model if available)")
    return 'deepseek-ai/DeepSeek-OCR'

def run_ocr(image_path, output_dir="./output", mode="free", quality="gundam", use_flash_attn=None):
    """
    Run OCR on an image

    Args:
        image_path: Path to input image
        output_dir: Directory to save results
        mode: OCR mode - 'free', 'markdown', 'grounding', 'figure', or 'detailed'
        quality: Quality mode - 'tiny', 'small', 'base', 'large', or 'gundam'
        use_flash_attn: Use flash attention (None=auto-detect, True=force, False=use eager)
    """

    # Check CUDA status
    check_cuda_status()

    # Validate image
    if not os.path.exists(image_path):
        print(f"ERROR: Image not found: {image_path}")
        return False

    # Setup output directory
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Setup model path (can be local path or HuggingFace model ID)
    model_path = setup_model_files()

    # Determine prompt based on mode (aligned with official DeepSeek-OCR README)
    prompts = {
        'free': "<image>\nFree OCR.",                                           # Without layouts
        'markdown': "<image>\n<|grounding|>Convert the document to markdown.",  # Document
        'grounding': "<image>\n<|grounding|>OCR this image.",                   # Other image with bounding boxes
        'figure': "<image>\nParse the figure.",                                  # Figures in document
        'detailed': "<image>\nDescribe this image in detail."                   # General description
    }
    prompt = prompts.get(mode, prompts['free'])

    # Determine quality settings (aligned with official DeepSeek-OCR README)
    quality_settings = {
        'tiny': {'base_size': 512, 'image_size': 512, 'crop_mode': False},   # 64 vision tokens
        'small': {'base_size': 640, 'image_size': 640, 'crop_mode': False},  # 100 vision tokens
        'base': {'base_size': 1024, 'image_size': 1024, 'crop_mode': False}, # 256 vision tokens
        'large': {'base_size': 1280, 'image_size': 1280, 'crop_mode': False},# 400 vision tokens
        'gundam': {'base_size': 1024, 'image_size': 640, 'crop_mode': True}, # n×640×640 + 1×1024×1024 (dynamic, best quality)
    }
    settings = quality_settings.get(quality, quality_settings['gundam'])

    print("=" * 70)
    print("DeepSeek-OCR - Processing Image")
    print("=" * 70)
    print(f"Image: {image_path}")
    print(f"Output: {output_dir}")
    print(f"Mode: {mode}")
    print(f"Quality: {quality}")
    print(f"Settings: {settings}")
    print()

    # Load model
    print("Loading model and tokenizer...")
    print("(This may take 30-60 seconds on first load)")
    start_time = time.time()

    try:
        tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)

        # Determine attention implementation
        if use_flash_attn is None:
            # Auto-detect: try flash_attention_2, fallback to eager
            try:
                import flash_attn
                attn_impl = 'flash_attention_2'
                print("Using flash_attention_2 (faster)")
            except ImportError:
                attn_impl = 'eager'
                print("Flash attention not available, using eager attention")
                print("For better performance, install flash-attn (may require compilation on Windows)")
        elif use_flash_attn:
            attn_impl = 'flash_attention_2'
        else:
            attn_impl = 'eager'

        # Check if CUDA is available
        if torch.cuda.is_available():
            model = AutoModel.from_pretrained(
                model_path,
                _attn_implementation=attn_impl,
                trust_remote_code=True,
                use_safetensors=True,
                torch_dtype=torch.bfloat16,
                device_map='auto'
            ).eval()
        else:
            print("WARNING: Running on CPU - this will be VERY slow!")
            model = AutoModel.from_pretrained(
                model_path,
                _attn_implementation='eager',  # CPU always uses eager
                trust_remote_code=True,
                use_safetensors=True,
                torch_dtype=torch.float32,
                device_map='cpu'
            ).eval()

        load_time = time.time() - start_time
        print(f"✓ Model loaded in {load_time:.2f} seconds")
        print()

    except Exception as e:
        print(f"ERROR loading model: {e}")
        print()
        print("Troubleshooting:")
        print("  1. Download model using: hf.exe download deepseek-ai/DeepSeek-OCR")
        print("     (Or full path: C:\\Users\\YOUR_USERNAME\\AppData\\Roaming\\Python\\Python313\\Scripts\\hf.exe download deepseek-ai/DeepSeek-OCR)")
        print("  2. Check that you have enough GPU memory (needs ~6-8 GB)")
        print("  3. Try running with CPU only (set CUDA_VISIBLE_DEVICES=)")
        return False

    # Run inference
    print("Running OCR inference...")
    print("(This may take 30-90 seconds depending on image size)")
    inference_start = time.time()

    try:
        result = model.infer(
            tokenizer,
            prompt=prompt,
            image_file=image_path,
            output_path=output_dir,
            base_size=settings['base_size'],
            image_size=settings['image_size'],
            crop_mode=settings['crop_mode'],
            save_results=True,
            test_compress=True  # Enable compression testing (official default)
        )

        inference_time = time.time() - inference_start
        total_time = time.time() - start_time

        print(f"✓ OCR completed in {inference_time:.2f} seconds")
        print(f"✓ Total time: {total_time:.2f} seconds")
        print()

    except Exception as e:
        print(f"ERROR during inference: {e}")
        import traceback
        traceback.print_exc()
        return False

    # Display results
    print("=" * 70)
    print("RESULTS")
    print("=" * 70)

    if result and isinstance(result, str) and result.strip():
        print(result)
        print()

        # Save text result
        result_file = os.path.join(output_dir, 'ocr_result.txt')
        with open(result_file, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"✓ Text saved to: {result_file}")

    # Check for other output files
    result_mmd = os.path.join(output_dir, 'result.mmd')
    if os.path.exists(result_mmd):
        print(f"✓ Markdown saved to: {result_mmd}")

    result_img = os.path.join(output_dir, 'result_with_boxes.jpg')
    if os.path.exists(result_img):
        print(f"✓ Annotated image saved to: {result_img}")

    print()
    print(f"All outputs available in: {output_dir}/")
    print("=" * 70)

    return True

def main():
    parser = argparse.ArgumentParser(
        description='DeepSeek-OCR CLI for Windows with CUDA support',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python deepseek_ocr.py image.jpg
  python deepseek_ocr.py image.jpg --output ./my_results
  python deepseek_ocr.py image.jpg --mode markdown --quality gundam
  python deepseek_ocr.py document.jpg --mode figure --quality base
  python deepseek_ocr.py image.jpg --no-flash-attn
  python deepseek_ocr.py --download-test
  python deepseek_ocr.py --check-cuda

Modes (aligned with official DeepSeek-OCR):
  free       - Clean text without layouts (fast)
  markdown   - Convert document to markdown with structure
  grounding  - OCR with bounding boxes
  figure     - Parse figures in documents
  detailed   - Describe image in detail (not for OCR)

Quality (aligned with official DeepSeek-OCR):
  tiny   - 512×512   (64 tokens, fastest)
  small  - 640×640   (100 tokens, balanced)
  base   - 1024×1024 (256 tokens, good quality)
  large  - 1280×1280 (400 tokens, high quality)
  gundam - Dynamic    (n×640×640 + 1×1024×1024, best quality, default)
        """
    )

    parser.add_argument('image', nargs='?', help='Path to image file')
    parser.add_argument('-o', '--output', default='./output', help='Output directory (default: ./output)')
    parser.add_argument('-m', '--mode', choices=['free', 'markdown', 'grounding', 'figure', 'detailed'],
                       default='free', help='OCR mode (default: free)')
    parser.add_argument('-q', '--quality', choices=['tiny', 'small', 'base', 'large', 'gundam'],
                       default='gundam', help='Quality setting (default: gundam - best quality)')
    parser.add_argument('--flash-attn', action='store_true', help='Force use of flash attention')
    parser.add_argument('--no-flash-attn', action='store_true', help='Force use of eager attention')
    parser.add_argument('--check-cuda', action='store_true', help='Check CUDA status and exit')
    parser.add_argument('--download-test', action='store_true', help='Download test image and exit')

    args = parser.parse_args()

    # Handle special commands
    if args.check_cuda:
        check_cuda_status()
        return

    if args.download_test:
        download_test_image()
        return

    # Validate image argument
    if not args.image:
        parser.print_help()
        print()
        print("ERROR: Please provide an image file path")
        print()
        print("Quick start:")
        print("  1. python deepseek_ocr.py --download-test")
        print("  2. python deepseek_ocr.py test_image.jpeg")
        sys.exit(1)

    # Determine flash attention setting
    use_flash_attn = None
    if args.flash_attn:
        use_flash_attn = True
    elif args.no_flash_attn:
        use_flash_attn = False

    # Run OCR
    success = run_ocr(args.image, args.output, args.mode, args.quality, use_flash_attn)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
