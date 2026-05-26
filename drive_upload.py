import os
import pickle #  saved and load python objects
from googleapiclient.discovery import build 
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ['https://www.googleapis.com/auth/drive.file'] 

def get_drive_service():
    creds = None
    token_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'token.pickle')
    creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'credentials.json')

    if os.path.exists(token_path):
        with open(token_path, 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(creds_path):
                return None, "credentials.json not found. Please set up Google Drive API first."
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

    service = build('drive', 'v3', credentials=creds)
    return service, "connected"

def upload_to_drive(filepath, filename):
    try:
        service, status = get_drive_service()
        if service is None:
            return False, status

        file_metadata = {'name': filename}
        media = MediaFileUpload(filepath, resumable=True)
        file = service.files().create(body=file_metadata, media_body=media, fields='id').execute()
        return True, f"File uploaded to Google Drive! File ID: {file.get('id')}"
    except Exception as e:
        return False, f"Upload failed: {str(e)}"
