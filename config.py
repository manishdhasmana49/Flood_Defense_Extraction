# Configuration file for Flood Protection Structure Delineation App

# Application Settings
DEBUG = True
HOST = '0.0.0.0'
PORT = 5000

# Upload Settings
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'tif', 'tiff'}

# Processing Settings
DEFAULT_MODEL = 'unet'  # Options: unet, sam, hybrid
DEFAULT_SENSITIVITY = 'medium'  # Options: low, medium, high
USE_GPU = True  # Set to False if no GPU available

# LLM Settings
OLLAMA_URL = 'http://localhost:11434'
LLM_MODEL = 'llama2'  # Options: llama2, mistral, codellama, etc.
LLM_TIMEOUT = 30  # seconds
USE_LLM_BY_DEFAULT = True

# Detection Thresholds
MIN_STRUCTURE_AREA = 100  # Minimum area in pixels
CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence score (0-1)

# Visualization Settings
OVERLAY_ALPHA = 0.3  # Transparency of structure overlay (0-1)
BBOX_COLOR = (255, 0, 0)  # Blue color for bounding boxes (BGR)
MASK_COLOR = (0, 255, 0)  # Green color for structure masks (BGR)
LABEL_COLOR = (255, 255, 0)  # Yellow color for labels (BGR)

# Shapefile Export Settings
DEFAULT_EPSG = 4326  # WGS84 coordinate system
SHAPEFILE_COMPRESSION = True  # Create ZIP files

# Directory Settings (relative to app root)
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
MODEL_FOLDER = 'models'  # For storing trained model weights

# Advanced Detection Parameters
EDGE_DETECTION_THRESHOLD_LOW = 50
EDGE_DETECTION_THRESHOLD_HIGH = 150
MORPHOLOGY_KERNEL_SIZE = (15, 3)  # For detecting elongated structures
WATER_DETECTION_THRESHOLD = 80
GRADIENT_THRESHOLD = 50

# Sensitivity Presets
SENSITIVITY_PRESETS = {
    'low': {
        'min_area': 500,
        'confidence_threshold': 0.7,
        'edge_threshold_low': 70,
        'edge_threshold_high': 180
    },
    'medium': {
        'min_area': 100,
        'confidence_threshold': 0.5,
        'edge_threshold_low': 50,
        'edge_threshold_high': 150
    },
    'high': {
        'min_area': 50,
        'confidence_threshold': 0.3,
        'edge_threshold_low': 30,
        'edge_threshold_high': 120
    }
}

# Model-specific Settings
UNET_INPUT_SIZE = (256, 256)
SAM_CHECKPOINT = None  # Path to SAM checkpoint if using
SAM_MODEL_TYPE = 'vit_b'  # Options: vit_b, vit_l, vit_h

# Logging
LOG_LEVEL = 'INFO'  # Options: DEBUG, INFO, WARNING, ERROR
LOG_FILE = 'app.log'
