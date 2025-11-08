import os
from kiteconnect import KiteConnect
from src.token_manager import get_access_token
from dotenv import load_dotenv
from utils.helpers import log_event

load_dotenv()

api_key = os.getenv("API_KEY")

def fetch_holdings():
    """
    Fetch current holdings from Zerodha Kite API.
    """
    kite = KiteConnect(api_key=api_key)
    access_token = get_access_token(kite)
    kite.set_access_token(access_token)
    holdings = kite.holdings()
    log_event(f"Fetched {len(holdings)} holdings.")
    return holdings
