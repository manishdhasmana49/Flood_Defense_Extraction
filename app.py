from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
import json
from modules.image_processor import ImageProcessor
from modules.llm_analyzer import LLMAnalyzer
from modules.shapefile_exporter import ShapefileExporter
import tempfile
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'tif', 'tiff'}

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Initialize modules
image_processor = ImageProcessor()
llm_analyzer = LLMAnalyzer()
shapefile_exporter = ShapefileExporter()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        return jsonify({
            'success': True,
            'filename': unique_filename,
            'message': 'File uploaded successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/process', methods=['POST'])
def process_image():
    try:
        data = request.json
        filename = data.get('filename')
        use_llm = data.get('use_llm', True)
        model_type = data.get('model_type', 'unet')  # unet or sam
        
        if not filename:
            return jsonify({'error': 'Filename required'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        # Process image to detect flood protection structures
        print(f"Processing image with model: {model_type}")
        segmentation_result = image_processor.segment_structures(filepath, model_type)
        
        # Extract structure information
        structures = image_processor.extract_structures(segmentation_result)
        
        # Use LLM for enhanced analysis if requested
        llm_analysis = None
        if use_llm and structures:
            print("Analyzing structures with LLM...")
            llm_analysis = llm_analyzer.analyze_structures(filepath, structures)
        
        # Generate output visualization
        output_filename = f"processed_{filename}"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        image_processor.save_visualization(filepath, segmentation_result, structures, output_path)
        
        return jsonify({
            'success': True,
            'output_image': output_filename,
            'structures': structures,
            'llm_analysis': llm_analysis,
            'message': f'Detected {len(structures)} flood protection structure(s)'
        })
    
    except Exception as e:
        print(f"Error processing image: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/export_shapefile', methods=['POST'])
def export_shapefile():
    try:
        data = request.json
        filename = data.get('filename')
        structures = data.get('structures')
        
        if not filename or not structures:
            return jsonify({'error': 'Filename and structures required'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        # Export to shapefile
        output_name = f"flood_structures_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shapefile_path = shapefile_exporter.export(
            structures, 
            filepath,
            os.path.join(app.config['OUTPUT_FOLDER'], output_name)
        )
        
        # Create zip file with all shapefile components
        zip_path = shapefile_exporter.create_zip(shapefile_path)
        
        return jsonify({
            'success': True,
            'download_url': f'/download/{os.path.basename(zip_path)}',
            'message': 'Shapefile created successfully'
        })
    
    except Exception as e:
        print(f"Error exporting shapefile: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        filepath = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/output/<filename>')
def get_output_image(filename):
    try:
        filepath = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        if os.path.exists(filepath):
            return send_file(filepath, mimetype='image/png')
        return jsonify({'error': 'Image not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
