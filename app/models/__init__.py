"""Models package — import all models here so SQLAlchemy can discover them."""

from app.models.user import User          # noqa: F401
from app.models.career import CareerProfile, Recommendation, ChatHistory  # noqa: F401
