from flask import Flask, jsonify
from flask_cors import CORS
from flask import request

app = Flask(__name__)
CORS(app)

@app.get("/verify")
def verify():
    return jsonify({"code": "svc-125144fc4f"})

@app.get("/")
def home():
    return jsonify({"status": "ok"})

@app.post("/total")
def total():
    data = request.get_json(silent=True) or {}
    items = data.get("items") or []
    total = 0
    for it in items:
        if it.get("sku") == "ketchup":
            continue
        total += it.get("price", 0) * it.get("qty", 0)
    if len(items) > 0:
        total += 5
    return jsonify({"total": total})
