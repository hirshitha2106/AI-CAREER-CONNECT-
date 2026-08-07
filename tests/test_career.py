"""
Tests — Career endpoints.
"""

import pytest
from app import create_app, db
from app.models.user import User


@pytest.fixture
def auth_client():
    """Test client with an authenticated user."""
    app = create_app('testing')
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            user = User(username='career_user', email='career@test.com')
            user.set_password('pass123')
            db.session.add(user)
            db.session.commit()

            client.post('/auth/login', data={
                'email': 'career@test.com',
                'password': 'pass123',
            })
        yield client


def test_profile_page(auth_client):
    """Authenticated user can view career profile."""
    rv = auth_client.get('/career/profile')
    assert rv.status_code == 200
