from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.get("/verify")
def verify():
    return jsonify({"code": "svc-125144fc4f"})

@app.get("/")
def home():
    return jsonify({"status": "ok"})
