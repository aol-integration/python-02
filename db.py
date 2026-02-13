import requests
from config import ACCOUNT_API
import json

# Step 3: List databases and choose one
def list_db(access_token):
    r = requests.get(
        f"{ACCOUNT_API}/api/db-list.do",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    r.raise_for_status()
    return r.json()["d"]

# Step 4: Open selected database
def open_db(access_token, db_id):
    r = requests.get(
        f"{ACCOUNT_API}/api/open-db.do?id={db_id}",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    r.raise_for_status()

    full = r.json()

    print("RAW OPEN DB RESPONSE:")
    print(full)

    resp = r.json()
    host = resp["host"]
    session = resp["session"]
    
    return host, session



