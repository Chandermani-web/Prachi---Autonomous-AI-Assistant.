$ErrorActionPreference = "Stop"
if (!(Test-Path .venv)) { py -3.11 -m venv .venv }
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env; Write-Host "Edit .env with rotated credentials, then rerun migrations." }
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
