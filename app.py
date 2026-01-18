"""
Simple Flask REST API for DevOps CI/CD Pipeline Demo.

This application demonstrates a basic REST API that will be used
to showcase a production-grade CI/CD pipeline with security scanning,
quality gates, and containerization.
"""

from flask import Flask, jsonify
import os
from datetime import datetime

app = Flask(__name__)

# Application version
VERSION = "1.0.0"


@app.route('/')
def home():
    """Home endpoint returning welcome message."""
    return jsonify({
        "message": "Welcome to DevOps CI/CD Demo API",
        "version": VERSION,
        "status": "running"
    })


@app.route('/health')
def health():
    """Health check endpoint for container orchestration."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": VERSION
    })


@app.route('/info')
def info():
    """Application info endpoint."""
    return jsonify({
        "app_name": "DevOps CI/CD Demo",
        "version": VERSION,
        "environment": os.getenv("ENVIRONMENT", "development"),
        "python_version": os.getenv("PYTHON_VERSION", "3.11")
    })


@app.route('/api/greet/<name>')
def greet(name):
    """Greet a user by name."""
    if not name or len(name) > 50:
        return jsonify({"error": "Invalid name"}), 400
    return jsonify({
        "message": f"Hello, {name}!",
        "timestamp": datetime.utcnow().isoformat()
    })


@app.route('/api/calculate/add/<int:a>/<int:b>')
def add(a, b):
    """Add two numbers."""
    return jsonify({
        "operation": "addition",
        "a": a,
        "b": b,
        "result": a + b
    })


@app.route('/api/calculate/multiply/<int:a>/<int:b>')
def multiply(a, b):
    """Multiply two numbers."""
    return jsonify({
        "operation": "multiplication",
        "a": a,
        "b": b,
        "result": a * b
    })


if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("ENVIRONMENT", "development") == "development"
    app.run(host='0.0.0.0', port=port, debug=debug)
