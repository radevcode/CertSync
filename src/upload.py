import os
from datetime import datetime
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle

SCOPES = ['https://www.googleapis.com/auth/drive.file']
SOURCE_DIR = "./data"
LOG_FILE = "./logs/certsync.log"
FOLDER_ID = "1SsxWX2hFoFmcUhf8RHgSf04W3zfwkyxb"


def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{ts}] {msg}\n")

def auth_drive():
    creds = None
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    return build("drive", "v3", credentials=creds)

def upload_file(service, filename):
    from googleapiclient.http import MediaFileUpload

    file_metadata = {
        'name':filename,
        'parents':[FOLDER_ID]
    }

    media = MediaFileUpload(
        os.path.join(SOURCE_DIR, filename),
        resumable=True
        )
    
    service.files().create(
        body=file_metadata,
        media_body=media,
        fields="id"
    ).execute()

def get_existing_files(service):
    existing = set()
    page_token = None

    while True:
        response = service.files().list(
            q=f"'{FOLDER_ID}' in parents and trashed=false",
            spaces='drive',
            fields='nextPageToken, files(name)',
            pageToken=page_token
        ).execute()

        for file in response.get('files', []):
            existing.add(file['name'])

        page_token = response.get('nextPageToken')
        if not page_token:
            break
    return existing

def main():
    service = auth_drive()
    existing_files = get_existing_files(service)
    log(f"Archivos existentes en Drive: {len(existing_files)}")

    files = os.listdir(SOURCE_DIR)
    if not files:
        log("No hay archivos para subir")
        return
    
    for f in files:
        if f in existing_files:
            log(f"Duplicado detectado, se omite: {f}")
            continue

        try:
            upload_file(service, f)
            log(f"Archivo subido: {f}")
        except Exception as e:
            log(f"ERROR con {f}: {e}")

    log("Proceso finalizado")

if __name__== "__main__":
    main()

