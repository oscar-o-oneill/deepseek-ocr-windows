# Alignment with Official DeepSeek-OCR

This document explains how our Windows implementation aligns with the official DeepSeek-OCR README.

## Changes Made (2025-10-23)

### 1. **Added Missing "Figure" Mode**

**Official prompt:**
```python
"<image>\nParse the figure."  # Figures in document
```

**Our implementation:**
```bash
python deepseek_ocr.py document.jpg --mode figure
```

This mode is specifically designed for parsing figures within documents.

### 2. **Updated Default Quality to "Gundam" Mode**

**Official default example:**
```python
res = model.infer(tokenizer, prompt=prompt, image_file=image_file,
                  output_path=output_path, base_size=1024, image_size=640,
                  crop_mode=True, ...)
```

This uses **Gundam mode** (dynamic resolution: n×640×640 + 1×1024×1024), which provides the best quality.

**Our change:**
- Changed default quality from `base` (1024×1024) to `gundam` (dynamic)
- Renamed `high` → `gundam` to match official terminology

**Why:** The official example uses Gundam mode as the recommended default for best results.

### 3. **Added Flash Attention Auto-Detection**

**Official preference:**
```python
model = AutoModel.from_pretrained(model_name, _attn_implementation='flash_attention_2', ...)
```

**Our implementation:**
```python
# Auto-detect: try flash_attention_2, fallback to eager
try:
    import flash_attn
    attn_impl = 'flash_attention_2'
except ImportError:
    attn_impl = 'eager'
```

**Manual control:**
```bash
# Force flash attention
python deepseek_ocr.py image.jpg --flash-attn

# Force eager attention (Windows compatibility)
python deepseek_ocr.py image.jpg --no-flash-attn
```

**Why:** Flash attention 2.7.3 is faster but may require compilation on Windows. Auto-detection provides best experience.

### 4. **Enabled test_compress by Default**

**Official:**
```python
res = model.infer(..., test_compress=True)
```

**Our change:**
```python
result = model.infer(..., test_compress=True)  # Enable compression testing
```

**Why:** Aligns with official recommendation for compression analysis.

### 5. **Updated Quality Settings Documentation**

**Official support modes:**
- Tiny: 512×512 (64 vision tokens)
- Small: 640×640 (100 vision tokens)
- Base: 1024×1024 (256 vision tokens)
- Large: 1280×1280 (400 vision tokens)
- Gundam: n×640×640 + 1×1024×1024 (dynamic)

**Our implementation:** Matches exactly with vision token counts documented.

### 6. **Updated Requirements**

**Official environment:**
- Python 3.12.9
- CUDA 11.8
- torch==2.6.0
- flash-attn==2.7.3

**Our approach:**
- Python 3.10+ (more compatible with Windows)
- CUDA 11.8 or 12.1 (RTX 3090 works great with both)
- torch>=2.0.0 (flexible, recommends 2.6.0)
- flash-attn==2.7.3 (optional, auto-fallback)

**Why:** Windows compatibility while maintaining official version preferences.

## Complete Mode Reference

All modes from official README are now supported:

```python
# Document OCR with structure
python deepseek_ocr.py doc.jpg --mode markdown

# General image OCR with bounding boxes
python deepseek_ocr.py image.jpg --mode grounding

# Clean text without layouts (fastest)
python deepseek_ocr.py image.jpg --mode free

# Parse figures in documents
python deepseek_ocr.py chart.jpg --mode figure

# General image description (not OCR)
python deepseek_ocr.py photo.jpg --mode detailed
```

## Quality Settings Reference

```bash
# Tiny: 512×512 (64 tokens) - Fastest
python deepseek_ocr.py image.jpg --quality tiny

# Small: 640×640 (100 tokens) - Balanced
python deepseek_ocr.py image.jpg --quality small

# Base: 1024×1024 (256 tokens) - Good quality
python deepseek_ocr.py image.jpg --quality base

# Large: 1280×1280 (400 tokens) - High quality
python deepseek_ocr.py image.jpg --quality large

# Gundam: Dynamic (n×640×640 + 1×1024×1024) - Best quality (DEFAULT)
python deepseek_ocr.py image.jpg --quality gundam
```

## Differences from Official (by Design)

### 1. Platform Support
- **Official:** Linux-focused (conda, bash scripts)
- **Ours:** Windows-focused (batch files, Python scripts, cross-platform)

### 2. Attention Implementation
- **Official:** Hardcoded flash_attention_2
- **Ours:** Auto-detection with fallback (better Windows compatibility)

### 3. Installation Method
- **Official:** conda + manual PyTorch + vLLM
- **Ours:** pip-based with automated setup scripts

### 4. vLLM Support
- **Official:** Includes vLLM for production inference
- **Ours:** Transformers-only (simpler, more Windows-compatible)

**Rationale:** Our implementation prioritizes Windows compatibility and ease of use while maintaining full feature parity with the official Transformers inference path.

## Compatibility Matrix

| Feature | Official | Our Implementation | Status |
|---------|----------|-------------------|--------|
| All prompt modes | ✅ | ✅ | **Complete** |
| All quality settings | ✅ | ✅ | **Complete** |
| Flash attention | ✅ | ✅ (auto-detect) | **Enhanced** |
| Transformers inference | ✅ | ✅ | **Complete** |
| vLLM inference | ✅ | ❌ | **Not included** |
| Linux support | ✅ | ✅ (Docker) | **Complete** |
| Windows support | ⚠️ | ✅ | **Enhanced** |
| Model parameters | ✅ | ✅ | **Matches** |
| test_compress | ✅ | ✅ | **Matches** |

## Performance Expectations

Using official Gundam mode (now default):

**RTX 3090:**
- Model loading: ~20-30 seconds
- Gundam mode inference: ~60-90 seconds (high quality)
- Base mode inference: ~30-45 seconds (faster)
- GPU memory: ~6-8 GB

**Official environment (A100-40G):**
- PDF concurrency: ~2500 tokens/s

Our implementation provides equivalent quality with Windows-friendly deployment.

## Migration Guide

If you were using our previous defaults:

### Old Usage (quality="base")
```bash
python deepseek_ocr.py image.jpg
# Used: 1024×1024, no cropping
```

### New Usage (quality="gundam", default)
```bash
python deepseek_ocr.py image.jpg
# Uses: dynamic cropping, best quality

# To get old behavior:
python deepseek_ocr.py image.jpg --quality base
```

### Recommendation
Use the new defaults (Gundam mode) for best quality. Use `--quality base` or `--quality small` for faster processing.

## References

- **Official DeepSeek-OCR:** https://github.com/deepseek-ai/DeepSeek-OCR
- **Official HuggingFace:** https://huggingface.co/deepseek-ai/DeepSeek-OCR
- **Arxiv Paper:** (link in official README)

## Summary

Our Windows implementation now **fully aligns** with official DeepSeek-OCR for all Transformers-based inference features, while adding Windows-specific enhancements for ease of use and compatibility.

**Key improvements:**
- ✅ All official modes supported
- ✅ Gundam mode as default (best quality)
- ✅ Flash attention with auto-fallback
- ✅ Official prompt templates
- ✅ Official quality settings and vision token counts
- ✅ Windows-friendly installation
- ✅ Cross-platform Python setup

**Last updated:** 2025-10-23
