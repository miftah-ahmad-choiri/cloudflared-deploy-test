from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    return render_template(
        "index.html",
        current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "ASP Ticketing",
    }
