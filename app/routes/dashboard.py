"""
Dashboard Blueprint — Dynamic dashboard with career analytics.
"""

from flask import Blueprint, render_template, jsonify, redirect, url_for
from flask_login import login_required, current_user
from app.models.career import Recommendation, ChatHistory

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
def index():
    """Render the main dynamic dashboard or redirect to login if not logged in."""
    if not current_user.is_authenticated:
        return redirect(url_for('auth.login'))

    recommendations = Recommendation.query.filter_by(user_id=current_user.id)\
        .order_by(Recommendation.created_at.desc()).limit(10).all()

    chat_count = ChatHistory.query.filter_by(user_id=current_user.id).count()

    return render_template(
        'dashboard/index.html',
        recommendations=recommendations,
        chat_count=chat_count,
    )


@dashboard_bp.route('/api/stats')
@login_required
def stats():
    """Return dashboard statistics as JSON (consumed by Chart.js)."""
    recommendations = Recommendation.query.filter_by(user_id=current_user.id).all()

    data = {
        'total_recommendations': len(recommendations),
        'avg_match_score': (
            round(sum(r.match_score for r in recommendations) / len(recommendations), 1)
            if recommendations else 0
        ),
        'scores': [r.match_score for r in recommendations],
        'titles': [r.title for r in recommendations],
        'chat_messages': ChatHistory.query.filter_by(user_id=current_user.id).count(),
    }

    return jsonify(data)
