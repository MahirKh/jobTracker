import os, openai
from dotenv import load_dotenv
load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def parse_email(email):
    prompt = f"""
    Extract job application details as JSON with the following fields:
    - Company
    - Role
    - Status (Applied, Interview, Rejected, Offer)
    - Date (if mentioned)
    - Any Link (if present)
    Email content:
    {email['subject']}
    {email['body']}
    """

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    return response.choices[0].message.content
