"""
Unit tests for Flask REST API.

These tests validate the business logic of our application
and are run as part of the CI pipeline to prevent regressions.
"""

import pytest
from app import app


@pytest.fixture
def client():
    """Create test client for Flask app."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHomeEndpoint:
    """Tests for the home endpoint."""

    def test_home_returns_200(self, client):
        """Test home endpoint returns 200 status."""
        response = client.get('/')
        assert response.status_code == 200

    def test_home_returns_welcome_message(self, client):
        """Test home endpoint returns welcome message."""
        response = client.get('/')
        data = response.get_json()
        assert "message" in data
        assert "Welcome" in data["message"]

    def test_home_returns_version(self, client):
        """Test home endpoint includes version."""
        response = client.get('/')
        data = response.get_json()
        assert "version" in data
        assert data["version"] == "1.0.0"


class TestHealthEndpoint:
    """Tests for the health check endpoint."""

    def test_health_returns_200(self, client):
        """Test health endpoint returns 200 status."""
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_returns_healthy_status(self, client):
        """Test health endpoint returns healthy status."""
        response = client.get('/health')
        data = response.get_json()
        assert data["status"] == "healthy"

    def test_health_includes_timestamp(self, client):
        """Test health endpoint includes timestamp."""
        response = client.get('/health')
        data = response.get_json()
        assert "timestamp" in data


class TestInfoEndpoint:
    """Tests for the info endpoint."""

    def test_info_returns_200(self, client):
        """Test info endpoint returns 200 status."""
        response = client.get('/info')
        assert response.status_code == 200

    def test_info_returns_app_name(self, client):
        """Test info endpoint returns app name."""
        response = client.get('/info')
        data = response.get_json()
        assert "app_name" in data


class TestGreetEndpoint:
    """Tests for the greet endpoint."""

    def test_greet_returns_greeting(self, client):
        """Test greet endpoint returns personalized greeting."""
        response = client.get('/api/greet/John')
        assert response.status_code == 200
        data = response.get_json()
        assert "Hello, John!" in data["message"]

    def test_greet_with_special_characters(self, client):
        """Test greet endpoint handles special names."""
        response = client.get('/api/greet/Mary-Jane')
        assert response.status_code == 200


class TestCalculateEndpoints:
    """Tests for calculation endpoints."""

    def test_add_positive_numbers(self, client):
        """Test addition of positive numbers."""
        response = client.get('/api/calculate/add/5/3')
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 8

    def test_add_zero(self, client):
        """Test addition with zero."""
        response = client.get('/api/calculate/add/0/5')
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 5

    def test_multiply_positive_numbers(self, client):
        """Test multiplication of positive numbers."""
        response = client.get('/api/calculate/multiply/4/5')
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 20

    def test_multiply_by_zero(self, client):
        """Test multiplication by zero."""
        response = client.get('/api/calculate/multiply/5/0')
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 0


class TestErrorHandling:
    """Tests for error handling."""

    def test_invalid_endpoint_returns_404(self, client):
        """Test that invalid endpoints return 404."""
        response = client.get('/invalid')
        assert response.status_code == 404
