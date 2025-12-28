# CertSync

CertSync es una herramienta en Python que automatiza la subida de certificados a Google Drive usando la Google Drive API.

## Features
- Autenticación OAuth 2.0
- Subida automática a carpeta específica (certificados)
- Logs de ejecución
- Estructura lista para DevOps

## Estructura
certsync/
├── src/
│   └── upload.py
├── data/
├── logs/
├── credentials.json (ignored)
├── token.pickle (ignored)
└── README.md

## Setup
```bash
git clone https://github.com/USUARIO/certsync.git
cd certsync
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
