from oauth import get_login_url, exchange_code
from db import list_db, open_db
from accurate_api import list_items, create_item, create_customer, pretty_print
from callback_server import run_callback_server, wait_for_code
import webbrowser



# Step 1: Start auto redirect callback server
run_callback_server()

print("\nOpening Accurate login page...\n")

login_url = get_login_url()
webbrowser.open(login_url)

print("Waiting for redirect callback...")

code = wait_for_code()


# Step 2: Exchange authorization code for token
token = exchange_code(code)

print("\nFULL TOKEN RESPONSE:")
print(token)
print("\nGRANTED SCOPE:")
print(token.get("scope"))

access_token = token["access_token"]


# Step 3: Get database list
dbs = list_db(access_token)

print("\nDatabases:")
for i, db in enumerate(dbs):
    print(f"{i}. {db['alias']}")

choice = int(input("\nChoose DB number: "))
db_id = dbs[choice]["id"]

# Step 4: Open database session
host, session = open_db(access_token, db_id)

# Step 5: Call API (clean cohesive usage)
print("\nFetching items...")
items = list_items(access_token, session, host)

if items:
    pretty_print(items)
else:
    print("Failed to fetch items")


print("\nCreating item...")
item_result = create_item(
    access_token,
    session,
    host,
    name="Item Python Test",
    price=10000,
    item_type="NON_INVENTORY"
)

if item_result:
    pretty_print(item_result)
else:
    print("Failed to create item")


print("\nCreating customer...")
customer_result = create_customer(
    access_token,
    session,
    host,
    name="Customer Offline",
    address="Jakarta",
    phone="08123456789"
)

if customer_result:
    pretty_print(customer_result)
else:
    print("Failed to create customer")

