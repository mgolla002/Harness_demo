import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")


@app.route("/")
def home():
    return "Happy Day"


@app.route("/version")
def version():
    return jsonify(version=VERSION)