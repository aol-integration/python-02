import os
from dotenv import load_dotenv

load_dotenv()

# OAuth2 Configuration
CLIENT_ID = os.getenv("ACCURATE_CLIENT_ID")
CLIENT_SECRET = os.getenv("ACCURATE_CLIENT_SECRET")

AUTHORIZE_URL = "https://account.accurate.id/oauth/authorize"
TOKEN_URL = "https://account.accurate.id/oauth/token"

REDIRECT_URI = "http://localhost:8000/callback"
SCOPE = "item_view+item_save+customer_save+sales_invoice_view+sales_invoice_save"

ACCOUNT_API = "https://account.accurate.id"