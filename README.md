# Flood Protection Structure Delineation Web App

An AI-powered web application for detecting and delineating flood protection structures (levees, dikes, embankments, flood walls) from satellite imagery using advanced computer vision techniques and open-source LLM models.

## Features

🛡️ **Automated Structure Detection**
- Detects flood protection structures from satellite imagery
- Supports multiple segmentation models (U-Net, SAM, Hybrid)
- Advanced computer vision techniques for accurate delineation

🤖 **LLM-Enhanced Analysis**
- Integration with open-source LLM (Ollama/Llama2)
- Intelligent structure classification and risk assessment
- Automated recommendations for monitoring and improvement

💾 **Shapefile Export**
- Export detected structures as industry-standard shapefiles
- Compatible with all major GIS software (ArcGIS, QGIS, etc.)
- Includes complete attribute data and georeferencing

🎨 **Interactive Web Interface**
- User-friendly drag-and-drop interface
- Real-time visualization of detected structures
- Configurable detection parameters

## Technology Stack

- **Backend**: Flask (Python)
- **Computer Vision**: OpenCV, PyTorch, scikit-image
- **LLM Integration**: Ollama (Llama2, Mistral, or other models)
- **Geospatial**: GDAL/OGR for shapefile export
- **Frontend**: HTML5, CSS3, JavaScript

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- (Optional) Ollama for LLM features

### Step 1: Clone or Download the Project

```powershell
cd "d:\90_Personal_Folders\ManishD\Ideas\new"
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Install GDAL (for shapefile export)

GDAL can be tricky to install on Windows. Use one of these methods:

**Option A: Using conda (Recommended)**
```powershell
conda install -c conda-forge gdal
```

**Option B: Using pip with pre-built wheels**
```powershell
# Download appropriate wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#gdal
pip install GDAL-3.4.3-cp39-cp39-win_amd64.whl
```

**Option C: Using OSGeo4W**
- Download and install OSGeo4W from https://trac.osgeo.org/osgeo4w/

### Step 5: (Optional) Install Ollama for LLM Features

1. Download Ollama from https://ollama.ai
2. Install and run:
```powershell
ollama run llama2
```

The app will work without Ollama but with reduced LLM capabilities (using rule-based analysis instead).

## Usage

### Starting the Application

```powershell
python app.py
```

The application will start at `http://localhost:5000`

### Using the Web Interface

1. **Upload Image**: Drag and drop or click to upload a satellite image (PNG, JPG, TIFF)
2. **Configure Options**:
   - Select segmentation model (U-Net, SAM, or Hybrid)
   - Enable/disable LLM analysis
   - Set detection sensitivity
3. **Process**: Click "Process Image & Detect Structures"
4. **Review Results**: View detected structures with visualization
5. **Export**: Download as shapefile (ZIP) for GIS analysis

### Supported Image Formats

- PNG (.png)
- JPEG (.jpg, .jpeg)
- GeoTIFF (.tif, .tiff)

### API Endpoints

For programmatic access:

**Upload Image**
```
POST /upload
Content-Type: multipart/form-data
Body: file=<image_file>
```

**Process Image**
```
POST /process
Content-Type: application/json
Body: {
  "filename": "image.tif",
  "model_type": "unet",
  "use_llm": true,
  "sensitivity": "medium"
}
```

**Export Shapefile**
```
POST /export_shapefile
Content-Type: application/json
Body: {
  "filename": "image.tif",
  "structures": [...]
}
```

## Project Structure

```
new/
├── app.py                          # Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── templates/
│   └── index.html                  # Web interface
├── modules/
│   ├── __init__.py
│   ├── image_processor.py          # Image segmentation & processing
│   ├── llm_analyzer.py             # LLM integration
│   └── shapefile_exporter.py       # Shapefile export functionality
├── uploads/                        # Uploaded images (created automatically)
└── outputs/                        # Processed results (created automatically)
```

## Advanced Features

### Custom Model Training

The U-Net architecture can be trained on custom datasets:

```python
from modules.image_processor import UNet
import torch

model = UNet(in_channels=3, out_channels=1)
# Train model with your labeled data
# Save weights: torch.save(model.state_dict(), 'model_weights.pth')
```

### LLM Model Selection

Edit `modules/llm_analyzer.py` to change the LLM model:

```python
self.model = "llama2"  # Options: llama2, mistral, codellama, etc.
```

### Batch Processing

For processing multiple images programmatically:

```python
import requests

files = ['image1.tif', 'image2.tif', 'image3.tif']
for file in files:
    # Upload
    with open(file, 'rb') as f:
        response = requests.post('http://localhost:5000/upload', 
                               files={'file': f})
    
    # Process
    filename = response.json()['filename']
    requests.post('http://localhost:5000/process',
                 json={'filename': filename, 'model_type': 'hybrid'})
```

## Troubleshooting

### GDAL Import Error

If you get `ImportError: No module named 'osgeo'`:
- Install GDAL using conda or pre-built wheels
- Make sure GDAL is in your system PATH

### Ollama Connection Error

If LLM features don't work:
- Ensure Ollama is installed and running
- Check if `ollama serve` is active
- Verify the model is pulled: `ollama pull llama2`
- The app will fallback to rule-based analysis if Ollama is unavailable

### Out of Memory

For large images:
- Reduce image size before processing
- Use U-Net instead of SAM (less memory intensive)
- Close other applications

### PyTorch CUDA Issues

To use GPU acceleration:
```powershell
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

## Performance Tips

1. **Image Size**: Images larger than 2000x2000 pixels may take longer to process
2. **Model Selection**: 
   - U-Net: Fast, good for most cases
   - SAM: Slower but more accurate
   - Hybrid: Best results but slowest
3. **GPU Acceleration**: Use CUDA-enabled PyTorch for faster processing

## Contributing

Contributions are welcome! Areas for improvement:
- Integration with actual SAM (Segment Anything Model)
- Pre-trained model weights for flood structures
- Support for more image formats (Landsat, Sentinel-2)
- Enhanced LLM prompts and analysis
- Real-time processing for video streams

## License

MIT License - Feel free to use and modify for your projects.

## Citations

If you use this application in research, please cite:

```
@software{flood_structure_detection,
  title={Flood Protection Structure Delineation Web App},
  author={Your Name},
  year={2024},
  url={https://github.com/yourusername/flood-structure-detection}
}
```

## Acknowledgments

- OpenCV community for computer vision tools
- Ollama team for accessible LLM inference
- GDAL/OGR for geospatial data handling
- PyTorch team for deep learning framework

## Contact & Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Email: your.email@example.com

---

**Note**: This is a prototype application. For production use in critical infrastructure monitoring, additional validation and ground-truthing are recommended.
