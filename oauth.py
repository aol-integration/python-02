import requests
from config import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, SCOPE

# OAuth2 Endpoints
TOKEN_URL = "https://account.accurate.id/oauth/token"
AUTHORIZE_URL = "https://account.accurate.id/oauth/authorize"

# Step 1: Get authorization code
def get_login_url():
    return (
        f"{AUTHORIZE_URL}?response_type=code"
        f"&client_id={CLIENT_ID}"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope={SCOPE}"
    )

# Step 2: Exchange authorization code for access token
def exchange_code(code):
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI
    }

    r = requests.post(
        TOKEN_URL,
        data=data,
        auth=(CLIENT_ID, CLIENT_SECRET),
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )

    print("TOKEN STATUS:", r.status_code)
    print("TOKEN RESPONSE:", r.text)

    r.raise_for_status()
    return r.json()
