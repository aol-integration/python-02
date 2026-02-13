from flask import Flask, request
import threading

app = Flask(__name__)

auth_code = None

@app.route("/callback")
def callback():
    global auth_code
    auth_code = request.args.get("code")
    return "Login successful. You may close this tab."

def start_server():
    app.run(port=8000)

def wait_for_code():
    global auth_code
    while auth_code is None:
        pass
    return auth_code

def run_callback_server():
    thread = threading.Thread(target=start_server)
    thread.daemon = True
    thread.start()
