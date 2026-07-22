#!/usr/bin/env python3
"""
Network Inventory REST API
A minimal Flask API providing CRUD access to a network device inventory.

Usage:
    python app.py
"""

import json
import os
from flask import Flask, jsonify, request, abort

app = Flask(__name__)
INVENTORY_FILE = "inventory.json"


def load_inventory():
    if not os.path.exists(INVENTORY_FILE):
        return []
    with open(INVENTORY_FILE, "r") as f:
        return json.load(f)


def save_inventory(devices):
    with open(INVENTORY_FILE, "w") as f:
        json.dump(devices, f, indent=2)


@app.route("/devices", methods=["GET"])
def list_devices():
    return jsonify(load_inventory())


@app.route("/devices/<hostname>", methods=["GET"])
def get_device(hostname):
    devices = load_inventory()
    device = next((d for d in devices if d["hostname"] == hostname), None)
    if device is None:
        abort(404, description=f"Device '{hostname}' not found")
    return jsonify(device)


@app.route("/devices", methods=["POST"])
def add_device():
    new_device = request.get_json()
    if not new_device or "hostname" not in new_device:
        abort(400, description="Request body must include at least 'hostname'")

    devices = load_inventory()
    if any(d["hostname"] == new_device["hostname"] for d in devices):
        abort(409, description=f"Device '{new_device['hostname']}' already exists")

    devices.append(new_device)
    save_inventory(devices)
    return jsonify(new_device), 201


@app.route("/devices/<hostname>", methods=["PUT"])
def update_device(hostname):
    updated_fields = request.get_json()
    devices = load_inventory()

    for i, d in enumerate(devices):
        if d["hostname"] == hostname:
            devices[i].update(updated_fields)
            save_inventory(devices)
            return jsonify(devices[i])

    abort(404, description=f"Device '{hostname}' not found")


@app.route("/devices/<hostname>", methods=["DELETE"])
def delete_device(hostname):
    devices = load_inventory()
    filtered = [d for d in devices if d["hostname"] != hostname]

    if len(filtered) == len(devices):
        abort(404, description=f"Device '{hostname}' not found")

    save_inventory(filtered)
    return "", 204


@app.errorhandler(404)
@app.errorhandler(400)
@app.errorhandler(409)
def handle_error(e):
    return jsonify(error=str(e.description)), e.code


if __name__ == "__main__":
    app.run(debug=True, port=5000)
