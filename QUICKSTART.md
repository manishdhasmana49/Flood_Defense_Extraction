# Quick Start Guide - Flood Protection Structure Delineation App

## ✅ Installation Complete!

All dependencies have been successfully installed in the `app` conda environment.

## 🚀 Running the Application

### Option 1: Using the startup script (Easiest)
Double-click `run_app.bat` in File Explorer

### Option 2: Using PowerShell
```powershell
.\run_app.ps1
```

### Option 3: Manual command
```powershell
conda run -n app python app.py
```

## 🌐 Accessing the Web Interface

Once the app starts, open your web browser and go to:
```
http://localhost:5000
```

You should see the message:
```
 * Running on http://0.0.0.0:5000
```

## 📝 Using the Application

1. **Upload Image**: Drag and drop a satellite image (PNG, JPG, TIFF)
2. **Configure**:
   - Select AI model (U-Net, SAM, or Hybrid)
   - Enable/disable LLM analysis
   - Set detection sensitivity
3. **Process**: Click "Process Image & Detect Structures"
4. **Review**: View detected flood protection structures
5. **Export**: Download results as shapefile (ZIP)

## 🔧 Optional: LLM Features

For enhanced AI analysis, install Ollama:
1. Download from https://ollama.ai
2. Install and run:
   ```powershell
   ollama run llama2
   ```

The app works without Ollama but provides more basic analysis.

## 📦 Installed Packages

- ✅ Flask - Web framework
- ✅ OpenCV - Image processing
- ✅ PyTorch - Deep learning
- ✅ scikit-image - Advanced image analysis
- ✅ GDAL - Geospatial data handling
- ✅ NumPy, SciPy, Pillow - Scientific computing

## 🛑 Stopping the Application

Press `Ctrl+C` in the terminal window to stop the server.

## 📚 Documentation

See `README.md` for comprehensive documentation including:
- API endpoints
- Advanced features
- Troubleshooting
- Custom model training

## ❗ Troubleshooting

**App doesn't start:**
- Make sure conda environment 'app' is activated
- Check if port 5000 is available

**Import errors:**
- Verify all packages installed: `conda list -n app`
- Reinstall if needed: See README.md

**GDAL errors:**
- GDAL is installed from conda-forge
- If issues persist, use OSGeo4W installer

## 🎉 You're Ready!

Your flood protection structure delineation application is now set up and ready to use!

For any issues or questions, refer to the README.md file.
