Write-Host "========================================"
Write-Host "Installation de l'environnement LTX-Video"
Write-Host "========================================"

# Vérification de Python
if (-not (Get-Command "python" -ErrorAction SilentlyContinue)) {
    Write-Host "Python n'est pas installé ou n'est pas dans le PATH." -ForegroundColor Red
    exit 1
}

# Création de l'environnement virtuel
Write-Host "1. Création de l'environnement virtuel (.venv)..."
python -m venv .venv

# Activation et installation
Write-Host "2. Installation des dépendances (cela peut prendre quelques minutes)..."
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "========================================"
Write-Host "Installation terminée !" -ForegroundColor Green
Write-Host "Pour générer une vidéo, tapez :"
Write-Host ".\.venv\Scripts\python.exe generate_video.py --prompt `"Un chat qui danse sur tiktok, cinématique`""
