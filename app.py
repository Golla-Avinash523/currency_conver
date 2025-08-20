import os
import sys

def resource_path(relative_path: str) -> str:
    """
    Return absolute path to resource, works for dev and for PyInstaller bundle.
    """
    if getattr(sys, 'frozen', False):  # running as bundle
        base_path = sys._MEIPASS  # PyInstaller temporary folder
    else:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# create Flask app using explicit folders
TEMPLATES_DIR = resource_path("templates")
STATIC_DIR = resource_path("static")

from flask import Flask
app = Flask(__name__, template_folder=TEMPLATES_DIR, static_folder=STATIC_DIR)

from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://api.frankfurter.app/latest"

@app.route("/", methods=["GET", "POST"])
def currency():
    converted_amount = None
    error = None

    if request.method == "POST":
        try:
            amount = float(request.form["amount"])
            from_currency = request.form["from_currency"].upper()
            to_currency = request.form["to_currency"].upper()

            if from_currency == to_currency:
                converted_amount = amount
            else:
                response = requests.get(f"{API_URL}?amount={amount}&from={from_currency}&to={to_currency}")
                data = response.json()

                if "rates" in data:
                    converted_amount = data["rates"][to_currency]
                else:
                    error = "Invalid currency code or API error."
        except Exception as e:
            error = str(e)

    return render_template("currency.html", result=converted_amount, error=error)

if __name__ == "__main__":
    app.run(debug=True)
# ... all imports, route definitions, etc. above ...

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

