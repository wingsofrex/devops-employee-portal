from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from psycopg2 import connect, Error
from psycopg2.extras import RealDictCursor
import os
import socket
import time

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

DB_CONFIG = {
    "host": os.environ["DB_HOST"],
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "postgres"),
    "user": os.environ["DB_USER"],
    "password": os.environ["DB_PASSWORD"],
    "sslmode": "require",
    "connect_timeout": 5,
}


def get_db_connection():
    return connect(**DB_CONFIG)


def initialize_database():
    """Create the employee table and seed it once, safely across app instances."""
    last_error = None

    # Allow time for RDS connectivity during a fresh deployment.
    for attempt in range(12):
        try:
            with get_db_connection() as connection:
                with connection.cursor() as cursor:
                    # Serialize initialization when both EC2 instances start together.
                    cursor.execute("SELECT pg_advisory_xact_lock(123456789)")

                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS employees (
                            id SERIAL PRIMARY KEY,
                            name VARCHAR(100) NOT NULL,
                            role VARCHAR(100) NOT NULL
                        )
                    """)

                    cursor.execute("SELECT COUNT(*) FROM employees")
                    if cursor.fetchone()[0] == 0:
                        cursor.executemany(
                            "INSERT INTO employees (name, role) VALUES (%s, %s)",
                            [
                                ("John", "DevOps Engineer"),
                                ("Sarah", "Software Engineer"),
                                ("David", "Cloud Engineer"),
                            ],
                        )
            print("Database initialization completed.")
            return
        except Error as error:
            last_error = error
            print(f"Database connection attempt {attempt + 1}/12 failed.")
            time.sleep(5)

    raise RuntimeError(
        f"Could not initialize the database after 12 attempts: {last_error}"
    )


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/instance")
def instance():
    return jsonify({
        "hostname": socket.gethostname(),
        "instance_id": os.getenv("INSTANCE_ID", "local-instance"),
    })


@app.route("/employees", methods=["GET"])
def get_employees():
    try:
        with get_db_connection() as connection:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    "SELECT id, name, role FROM employees ORDER BY id"
                )
                employees = cursor.fetchall()
        return jsonify(employees)
    except Error:
        app.logger.exception("Could not retrieve employees from the database.")
        return jsonify({"error": "Database temporarily unavailable"}), 503


@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required"}), 400

    name = data.get("name")
    role = data.get("role")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Name is required"}), 400

    if not isinstance(role, str) or not role.strip():
        return jsonify({"error": "Role is required"}), 400

    try:
        with get_db_connection() as connection:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """
                    INSERT INTO employees (name, role)
                    VALUES (%s, %s)
                    RETURNING id, name, role
                    """,
                    (name.strip(), role.strip()),
                )
                employee = cursor.fetchone()

        return jsonify(employee), 201
    except Error:
        app.logger.exception("Could not add employee to the database.")
        return jsonify({"error": "Database temporarily unavailable"}), 503


# Initialize the shared database when the application starts.
initialize_database()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
