from gmail_service import get_gmail_service, fetch_emails
from ai_parser import parse_email
from sheets_service import get_sheets_service, append_to_sheet
import json, os
from dotenv import load_dotenv

load_dotenv()

def main():
    gmail_service = get_gmail_service()
    sheets_service = get_sheets_service()

    emails = fetch_emails(gmail_service, os.getenv("GMAIL_QUERY"))
    for email in emails:
        parsed = parse_email(email)
        data = json.loads(parsed)
        append_to_sheet(sheets_service, data)
        print(f"✅ Added: {data.get('Company')} - {data.get('Status')}")

if __name__ == "__main__":
    main()
