"""
Tests — Authentication routes.
"""

import pytest
from app import create_app, db


@pytest.fixture
def client():
    app = create_app('testing')
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client


def test_register_page(client):
    """GET /auth/register should return 200."""
    rv = client.get('/auth/register')
    assert rv.status_code == 200
    assert b'Create Account' in rv.data


def test_login_page(client):
    """GET /auth/login should return 200."""
    rv = client.get('/auth/login')
    assert rv.status_code == 200
    assert b'Welcome Back' in rv.data


def test_register_and_login(client):
    """Register a new user, then log in successfully."""
    # Register
    rv = client.post('/auth/register', data={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'secret123',
    }, follow_redirects=True)
    assert rv.status_code == 200

    # Login
    rv = client.post('/auth/login', data={
        'email': 'test@example.com',
        'password': 'secret123',
    }, follow_redirects=True)
    assert rv.status_code == 200
