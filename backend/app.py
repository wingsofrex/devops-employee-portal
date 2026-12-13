
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import socket

app = Flask(__name__)
CORS(app)

# Locate the frontend directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

# Temporary in-memory employee data
employees = [
    {"id": 1, "name": "John", "role": "DevOps Engineer"},
    {"id": 2, "name": "Sarah", "role": "Software Engineer"},
    {"id": 3, "name": "David", "role": "Cloud Engineer"}
]


# Serve frontend homepage
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


# Serve frontend CSS and JavaScript
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


# Application health check
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Display container or instance information
@app.route("/instance")
def instance():
    return jsonify({
        "hostname": socket.gethostname(),
        "instance_id": os.getenv("INSTANCE_ID", "local-instance")
    })


# Get all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)


# Add a new employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("role"):
        return jsonify({
            "error": "Name and role are required"
        }), 400

    employee = {
        "id": max([e["id"] for e in employees], default=0) + 1,
        "name": data["name"],
        "role": data["role"]
    }

    employees.append(employee)

    return jsonify(employee), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
