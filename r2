# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Install GDAL (for shapefile support)
conda install -c conda-forge gdal

# (Optional) Install Ollama for LLM features
# Download from https://ollama.ai, then:
ollama run llama2

# Run the application
python app.py