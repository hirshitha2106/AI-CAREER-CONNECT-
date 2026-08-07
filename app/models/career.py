"""
Career Models — stores career profiles, AI recommendations, and chat history.
"""

from datetime import datetime, timezone
from app import db


class CareerProfile(db.Model):
    """Extended career-related profile for a user."""

    __tablename__ = 'career_profiles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    skills = db.Column(db.Text, default='')           # comma-separated skills
    interests = db.Column(db.Text, default='')         # comma-separated interests
    experience_years = db.Column(db.Integer, default=0)
    education = db.Column(db.String(200), default='')
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return f'<CareerProfile user_id={self.user_id}>'


class Recommendation(db.Model):
    """AI-generated career recommendation stored for history / dashboard."""

    __tablename__ = 'recommendations'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    match_score = db.Column(db.Float, default=0.0)     # 0–100 relevance %
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f'<Recommendation {self.title[:30]}>'


class ChatHistory(db.Model):
    """Log of user ↔ Mistral AI conversations."""

    __tablename__ = 'chat_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    role = db.Column(db.String(20), nullable=False)    # 'user' | 'assistant'
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f'<ChatHistory {self.role} #{self.id}>'
