"""Grade calculator API. Starter repository for Lab 4 (M116)."""
from flask import Flask, jsonify, request

from grades import module_status, weighted_average

app = Flask(__name__)


@app.post("/average")
def average():
    data = request.get_json(silent=True) or {}
    try:
        avg = weighted_average(data.get("grades", []))
    except ValueError as exc:
        return {"error": str(exc)}, 400
    return jsonify(average=avg, status=module_status(avg))


@app.get("/health")
def health():
    return {"status": "ok"}
