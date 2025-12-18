# Flood Protection Structure Delineation

AI-powered web application for detecting and delineating flood protection structures (levees, dikes, embankments, flood walls) from satellite imagery using advanced computer vision and open-source LLM models.

![Python](https://img.shields.io/badge/python-3.14-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.1.2-green.svg)
![PyTorch](https://img.shields.io/badge/pytorch-2.9.1-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- **🤖 AI-Powered Detection**: Multiple segmentation models (U-Net, SAM, Hybrid)
- **🧠 LLM Integration**: Enhanced analysis using Ollama (Llama2, Mistral)
- **🗺️ GIS Export**: Export detected structures as shapefiles
- **🎨 Interactive UI**: Beautiful web interface with drag-and-drop
- **⚡ Fast Processing**: Optimized for performance
- **📊 Detailed Analysis**: Structure classification, risk assessment, recommendations

## 🚀 Quick Start

### Prerequisites
- Python 3.10+ (3.14 recommended)
- Conda/Miniforge
- 4GB RAM minimum (8GB recommended)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/flood-structure-detection.git
cd flood-structure-detection
```

2. **Create conda environment**
```bash
conda create -n app python=3.14 -y
```

3. **Install dependencies**
```bash
# Install system packages
conda install -n app -c conda-forge gdal scikit-image -y

# Install Python packages
conda run -n app pip install flask werkzeug opencv-python pillow scipy requests numpy

# Install PyTorch
conda run -n app pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

4. **Run the application**
```bash
conda run -n app python app.py
```

5. **Open browser**
```
http://localhost:5000
```

See [QUICKSTART.md](QUICKSTART.md) for detailed instructions.

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 5 minutes
- **[INSTALL.md](INSTALL.md)** - Detailed installation guide
- **[DOCUMENTATION.md](DOCUMENTATION.md)** - Complete technical documentation
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Project overview

## 🎯 Usage

1. Upload a satellite image (PNG, JPG, TIFF)
2. Select AI model and detection settings
3. Process the image
4. Review detected structures
5. Export results as shapefile

## 🛠️ Technology Stack

- **Backend**: Flask
- **Computer Vision**: OpenCV, PyTorch, scikit-image
- **Geospatial**: GDAL
- **LLM**: Ollama (optional)
- **Frontend**: HTML5, CSS3, JavaScript

## 📁 Project Structure

```
.
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── modules/
│   ├── image_processor.py      # CV and AI processing
│   ├── llm_analyzer.py         # LLM integration
│   └── shapefile_exporter.py   # GIS export
├── templates/
│   └── index.html              # Web interface
├── uploads/                    # Temporary uploads
├── outputs/                    # Generated files
└── docs/                       # Documentation
```

## 🔧 Configuration

Edit `config.py` to customize:
- Detection sensitivity
- Model selection
- LLM settings
- Output formats

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenCV community for computer vision tools
- Ollama team for accessible LLM inference
- GDAL/OGR for geospatial data handling
- PyTorch team for deep learning framework

## 📧 Contact

For questions or support, please open an issue on GitHub.

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

**Note**: This is a research/development tool. For production use in critical infrastructure monitoring, additional validation and ground-truthing are recommended.
