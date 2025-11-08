import os
import datetime
from dotenv import load_dotenv
from utils.helpers import log_event

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
TOKEN_FILE = "access_token.txt"

def get_access_token(kite):
    """
    Returns the access token.
    Generates a new one if the existing token is expired (date mismatch).
    """
    today = datetime.date.today().isoformat()
    access_token = None

    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r") as f:
            data = f.read().strip().split("|")
            if len(data) == 2 and data[1] == today:
                return data[0]

    log_event("Generating new access token...")
    request_token = input("Enter request token from Kite login URL: ").strip()

    data = kite.generate_session(request_token, api_secret=API_SECRET)
    access_token = data["access_token"]

    with open(TOKEN_FILE, "w") as f:
        f.write(f"{access_token}|{today}")

    log_event("New access token generated and saved.")
    return access_token
