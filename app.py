from flask import Flask, jsonify
from flask_cors import CORS
from flask import request
from flask import Flask, jsonify, request

app = Flask(__name__)
CORS(app)

@app.get("/verify")
def verify():
    return jsonify({"code": "svc-125144fc4f"})

@app.get("/")
def home():
    return jsonify({"status": "ok", "version": 3})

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

def bad(msg):
    return jsonify({"error": msg}), 400

def is_whole(n):
    if isinstance(n, bool):
        return False
    if isinstance(n, int):
        return True
    return isinstance(n, float) and n.is_integer()

def is_number(n):
    return isinstance(n, (int, float)) and not isinstance(n, bool)

@app.post("/total")
def total():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return bad("body must be a JSON object")
    items = data.get("items")
    if not isinstance(items, list):
        return bad("items must be a list")

    total = 0
    for it in items:
        if not isinstance(it, dict):
            return bad("each item must be an object")
        qty = it.get("qty")
        price = it.get("price", 0)
        if not is_whole(qty) or qty < 1:
            return bad("qty must be a whole number >= 1")
        if it.get("sku") == "ketchup":
            price = 0
        if not is_number(price) or price < 0:
            return bad("price must be a number >= 0")
        total += price * qty

    if len(items) > 0:
        total += 5
    if isinstance(total, float) and total.is_integer():
        total = int(total)
    return jsonify({"total": total})
