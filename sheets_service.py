from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import os
from dotenv import load_dotenv

load_dotenv()

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
SHEET_ID = os.getenv("GOOGLE_SHEET_ID")

def get_sheets_service():
    creds = Credentials.from_service_account_file('config/credentials.json', scopes=SCOPES)
    return build('sheets', 'v4', credentials=creds)

def append_to_sheet(service, data):
    values = [[
        data.get('Company', ''),
        data.get('Role', ''),
        data.get('Status', ''),
        data.get('Date', ''),
        data.get('Link', '')
    ]]
    service.spreadsheets().values().append(
        spreadsheetId=SHEET_ID,
        range="Sheet1!A:E",
        valueInputOption="USER_ENTERED",
        body={"values": values}
    ).execute()
