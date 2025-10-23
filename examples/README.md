# Examples

This folder contains example scripts for common use cases.

## batch_process.bat

Process multiple images at once.

**Setup:**
```batch
# 1. Create images folder
mkdir images

# 2. Copy your images to the images folder
copy C:\path\to\your\images\*.jpg images\

# 3. Run batch processing
examples\batch_process.bat
```

**Customize:**
Edit `batch_process.bat` to change settings:
```batch
set INPUT_FOLDER=.\images        REM Folder with images
set OUTPUT_BASE=.\batch_output   REM Where to save results
set QUALITY=base                  REM Quality: tiny, small, base, large, high
set MODE=free                     REM Mode: free, markdown, grounding, detailed
```

**Output:**
Results are saved to `batch_output/[image_name]/`

## More Examples Coming Soon

- PDF processing
- API server
- GUI application
- Integration with other tools
