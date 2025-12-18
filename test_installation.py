"""
Test script to verify all components are working
Run this to ensure your installation is correct
"""

import sys

def test_imports():
    """Test all required imports"""
    print("Testing imports...")
    
    try:
        import flask
        print(f"✓ Flask {flask.__version__}")
    except ImportError as e:
        print(f"✗ Flask: {e}")
        return False
    
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__}")
    except ImportError as e:
        print(f"✗ OpenCV: {e}")
        return False
    
    try:
        import torch
        print(f"✓ PyTorch {torch.__version__}")
        print(f"  CUDA available: {torch.cuda.is_available()}")
    except ImportError as e:
        print(f"✗ PyTorch: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✓ NumPy {np.__version__}")
    except ImportError as e:
        print(f"✗ NumPy: {e}")
        return False
    
    try:
        import scipy
        print(f"✓ SciPy {scipy.__version__}")
    except ImportError as e:
        print(f"✗ SciPy: {e}")
        return False
    
    try:
        from PIL import Image
        print(f"✓ Pillow")
    except ImportError as e:
        print(f"✗ Pillow: {e}")
        return False
    
    try:
        from osgeo import gdal
        print(f"✓ GDAL {gdal.__version__}")
    except ImportError as e:
        print(f"✗ GDAL: {e}")
        print("  Note: GDAL is required for shapefile export")
        return False
    
    try:
        import skimage
        print(f"✓ scikit-image {skimage.__version__}")
    except ImportError as e:
        print(f"✗ scikit-image: {e}")
        return False
    
    try:
        import requests
        print(f"✓ Requests")
    except ImportError as e:
        print(f"✗ Requests: {e}")
        return False
    
    print("\n✅ All imports successful!")
    return True

def test_modules():
    """Test custom modules"""
    print("\nTesting custom modules...")
    
    try:
        from modules.image_processor import ImageProcessor
        print("✓ ImageProcessor")
    except Exception as e:
        print(f"✗ ImageProcessor: {e}")
        return False
    
    try:
        from modules.llm_analyzer import LLMAnalyzer
        print("✓ LLMAnalyzer")
    except Exception as e:
        print(f"✗ LLMAnalyzer: {e}")
        return False
    
    try:
        from modules.shapefile_exporter import ShapefileExporter
        print("✓ ShapefileExporter")
    except Exception as e:
        print(f"✗ ShapefileExporter: {e}")
        return False
    
    print("✅ All custom modules loaded!")
    return True

def test_directories():
    """Test required directories"""
    import os
    print("\nChecking directories...")
    
    required_dirs = ['uploads', 'outputs', 'templates', 'modules']
    
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✓ {dir_name}/")
        else:
            print(f"⚠ {dir_name}/ - creating...")
            os.makedirs(dir_name, exist_ok=True)
    
    return True

def test_pytorch():
    """Test PyTorch functionality"""
    print("\nTesting PyTorch...")
    
    try:
        import torch
        import torch.nn as nn
        
        # Create a simple tensor
        x = torch.rand(1, 3, 256, 256)
        print(f"✓ Created tensor: {x.shape}")
        
        # Test a simple conv layer
        conv = nn.Conv2d(3, 64, 3, padding=1)
        y = conv(x)
        print(f"✓ Conv2d output: {y.shape}")
        
        print("✅ PyTorch is working!")
        return True
    except Exception as e:
        print(f"✗ PyTorch test failed: {e}")
        return False

def test_opencv():
    """Test OpenCV functionality"""
    print("\nTesting OpenCV...")
    
    try:
        import cv2
        import numpy as np
        
        # Create a test image
        img = np.zeros((100, 100, 3), dtype=np.uint8)
        print(f"✓ Created image: {img.shape}")
        
        # Test basic operations
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        print(f"✓ Converted to grayscale: {gray.shape}")
        
        edges = cv2.Canny(gray, 50, 150)
        print(f"✓ Edge detection: {edges.shape}")
        
        print("✅ OpenCV is working!")
        return True
    except Exception as e:
        print(f"✗ OpenCV test failed: {e}")
        return False

def test_gdal():
    """Test GDAL functionality"""
    print("\nTesting GDAL...")
    
    try:
        from osgeo import gdal, ogr, osr
        
        # Test driver access
        driver = ogr.GetDriverByName('ESRI Shapefile')
        print(f"✓ Shapefile driver loaded")
        
        # Test spatial reference
        srs = osr.SpatialReference()
        srs.ImportFromEPSG(4326)
        print(f"✓ Spatial reference created")
        
        print("✅ GDAL is working!")
        return True
    except Exception as e:
        print(f"✗ GDAL test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("Flood Protection Structure Detection - System Test")
    print("="*60)
    
    tests = [
        ("Imports", test_imports),
        ("Custom Modules", test_modules),
        ("Directories", test_directories),
        ("PyTorch", test_pytorch),
        ("OpenCV", test_opencv),
        ("GDAL", test_gdal),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ {name} test crashed: {e}")
            results.append((name, False))
        print()
    
    print("="*60)
    print("Test Results:")
    print("="*60)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    all_passed = all(r[1] for r in results)
    
    print("="*60)
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
        print("Your system is ready to run the application.")
        print("\nTo start the app:")
        print("  1. Run: conda run -n app python app.py")
        print("  2. Or double-click: run_app.bat")
        print("  3. Open browser: http://localhost:5000")
    else:
        print("⚠️ SOME TESTS FAILED")
        print("Please check the errors above and reinstall missing packages.")
        print("\nSee INSTALL.md for installation instructions.")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
