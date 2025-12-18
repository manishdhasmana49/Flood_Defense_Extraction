# Installation Guide - Windows with Conda

## ✅ Your Environment is Already Set Up!

The application has been installed in the conda environment named `app`.

## 📋 What Was Installed

### Core Packages (via pip in conda env):
- Flask 3.1.2
- OpenCV 4.12.0
- NumPy 2.2.6
- Requests 2.32.5
- PyTorch 2.9.1 (CPU)
- TorchVision 0.24.1 (CPU)

### Geospatial Packages (via conda-forge):
- GDAL (latest from conda-forge)
- scikit-image 0.25.2
- SciPy 1.16.3

## 🚀 Quick Start

Run the application:
```powershell
.\run_app.bat
```

Or:
```powershell
conda run -n app python app.py
```

Then open: http://localhost:5000

## 🔄 For Fresh Installation on Another Machine

If you need to set this up on a different computer:

### Step 1: Install Miniforge/Miniconda
Download from: https://github.com/conda-forge/miniforge

### Step 2: Create Environment
```powershell
conda create -n app python=3.14 -y
```

### Step 3: Install Conda Packages
```powershell
conda install -n app -c conda-forge gdal scikit-image -y
```

### Step 4: Install Pip Packages
```powershell
conda run -n app pip install flask werkzeug opencv-python pillow scipy requests numpy
```

### Step 5: Install PyTorch
```powershell
conda run -n app pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Step 6: Run Application
```powershell
conda run -n app python app.py
```

## 📦 Package Purposes

- **Flask**: Web server framework
- **OpenCV**: Computer vision for image processing
- **PyTorch**: Deep learning framework (U-Net model)
- **scikit-image**: Advanced image analysis algorithms
- **GDAL**: Geographic data abstraction library (shapefile export)
- **NumPy/SciPy**: Scientific computing
- **Pillow**: Image loading and manipulation
- **Requests**: HTTP library for LLM communication

## 🔧 Optional Enhancements

### GPU Acceleration (if you have NVIDIA GPU)
```powershell
# Uninstall CPU version
conda run -n app pip uninstall torch torchvision

# Install CUDA version
conda run -n app pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### LLM Integration (Ollama)
1. Download Ollama: https://ollama.ai
2. Install and run:
   ```powershell
   ollama run llama2
   ```

The app will automatically use Ollama if available, otherwise fallback to rule-based analysis.

## ❓ Troubleshooting

### GDAL Installation Issues
If GDAL doesn't install via conda:
1. Download OSGeo4W: https://trac.osgeo.org/osgeo4w/
2. Install GDAL through OSGeo4W
3. Add to PATH

### PyTorch Import Errors
Ensure you're using the conda environment:
```powershell
conda activate app
python -c "import torch; print(torch.__version__)"
```

### Port Already in Use
Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed from 5000
```

## 📝 Environment Variables (Optional)

Create `.env` file in project root:
```
FLASK_DEBUG=True
OLLAMA_URL=http://localhost:11434
LLM_MODEL=llama2
```

## 🎯 Verification

Test your installation:
```powershell
conda run -n app python -c "import flask, cv2, torch, numpy, scipy, osgeo; print('All imports successful!')"
```

## 📚 Next Steps

1. Read `QUICKSTART.md` for usage instructions
2. See `README.md` for detailed documentation
3. Check `config.py` for configuration options

Your application is ready to detect flood protection structures from satellite imagery!
