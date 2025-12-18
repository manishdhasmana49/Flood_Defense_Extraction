# Start the Flood Protection Structure Delineation Web App
Write-Host "Starting Flood Protection Structure Delineation Web App..." -ForegroundColor Green
Write-Host ""
Write-Host "Activating conda environment 'app'..." -ForegroundColor Yellow
conda run -n app python app.py
