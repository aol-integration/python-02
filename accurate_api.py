import requests
import json

def pretty_print(data):
    print(json.dumps(data, indent=4, ensure_ascii=False))

# Helper function to build headers for API requests
def build_headers(access_token, session_id):
    return {
        "Authorization": f"Bearer {access_token}",
        "X-Session-ID": session_id,
        "Content-Type": "application/json"
    }


def api_get(host, endpoint, access_token, session_id, params=None):
    headers = build_headers(access_token, session_id)
    url = f"{host}/accurate/api/{endpoint}"

    try:
        r = requests.get(url, headers=headers, params=params, timeout=10)
        r.raise_for_status()
        return r.json()

    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.HTTPError as e:
        print("HTTP Error:", e)
        print("Response:", r.text)
    except Exception as e:
        print("Unexpected Error:", e)

    return None


def api_post(host, endpoint, access_token, session_id, payload=None):
    headers = build_headers(access_token, session_id)
    url = f"{host}/accurate/api/{endpoint}"

    try:
        r = requests.post(url, headers=headers, json=payload, timeout=10)
        r.raise_for_status()
        return r.json()

    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.HTTPError as e:
        print("HTTP Error:", e)
        print("Response:", r.text)
    except Exception as e:
        print("Unexpected Error:", e)

    return None


def list_items(access_token, session_id, host):
    params = {
        "fields": "id,no,name,itemType,unit"
    }
    return api_get(host, "item/list.do", access_token, session_id, params)


def create_item(access_token, session_id, host, name, price, item_type):
    payload = {
        "name": name,
        "unitPrice": price,
        "itemType": item_type
    }

    return api_post(host, "item/save.do", access_token, session_id, payload)


def create_customer(access_token, session_id, host, name, address, phone):
    payload = {
        "name": name,
        "address": address,
        "phone": phone
    }

    return api_post(host, "customer/save.do", access_token, session_id, payload)
