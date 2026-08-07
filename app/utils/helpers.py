"""
Helpers — reusable decorators, formatters, and validators.
"""

import functools
from flask import jsonify, request
from flask_login import current_user


def json_required(fn):
    """Decorator that ensures the request body is valid JSON."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        if not request.is_json:
            return jsonify({'error': 'Request must be JSON.'}), 415
        return fn(*args, **kwargs)
    return wrapper


def format_skills(raw: str) -> list[str]:
    """Split a comma-separated skills string into a clean list."""
    return [s.strip() for s in raw.split(',') if s.strip()]


def validate_email(email: str) -> bool:
    """Basic email format validation."""
    import re
    return bool(re.match(r'^[^@]+@[^@]+\.[^@]+$', email))
