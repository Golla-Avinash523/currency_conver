import threading
import webview

# Import the Flask app object from your app.py
# Ensure app.py defines: app = Flask(...)
from app import app

def run_flask():
    # NOTE: debug must be False to avoid double-launch from the reloader
    app.run(debug=False, host='127.0.0.1', port=5000)

if __name__ == '__main__':
    # Start Flask in a background thread
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    # Open a desktop window that points to the local Flask server
    webview.create_window("Currency Converter", "http://127.0.0.1:5000")
    webview.start()
