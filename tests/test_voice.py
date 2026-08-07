"""
Tests — Voice endpoints (placeholder).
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


def test_stt_requires_auth(client):
    """STT endpoint should redirect unauthenticated users."""
    rv = client.post('/voice/stt')
    assert rv.status_code == 302  # redirect to login


def test_tts_requires_auth(client):
    """TTS endpoint should redirect unauthenticated users."""
    rv = client.post('/voice/tts')
    assert rv.status_code == 302
