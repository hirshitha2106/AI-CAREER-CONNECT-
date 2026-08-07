"""
Career Blueprint — AI-powered career recommendations.
"""

from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models.career import CareerProfile, Recommendation, ChatHistory
from app.services.mistral_service import get_career_advice

career_bp = Blueprint('career', __name__, url_prefix='/career')


@career_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """View or update career profile."""
    career = CareerProfile.query.filter_by(user_id=current_user.id).first()

    if request.method == 'POST':
        if not career:
            career = CareerProfile(user_id=current_user.id)
            db.session.add(career)

        career.skills = request.form.get('skills', '')
        career.interests = request.form.get('interests', '')
        career.experience_years = int(request.form.get('experience_years', 0))
        career.education = request.form.get('education', '')
        db.session.commit()

        flash('Career profile updated!', 'success')
        return redirect(url_for('career.profile'))

    return render_template('career/recommendations.html', career=career)


@career_bp.route('/recommend', methods=['POST'])
@login_required
def recommend():
    """Ask Mistral AI for career recommendations based on the user's profile."""
    career = CareerProfile.query.filter_by(user_id=current_user.id).first()
    if not career:
        return jsonify({'error': 'Please fill out your career profile first.'}), 400

    prompt = (
        f"Given a person with skills: {career.skills}, "
        f"interests: {career.interests}, "
        f"experience: {career.experience_years} years, "
        f"education: {career.education}. "
        "Suggest 3 career paths with a relevance score (0-100) for each. "
        "Return JSON array with keys: title, description, match_score."
    )

    # Save user message
    db.session.add(ChatHistory(user_id=current_user.id, role='user', message=prompt))

    response_text = get_career_advice(prompt)

    # Save assistant reply
    db.session.add(ChatHistory(user_id=current_user.id, role='assistant', message=response_text))
    db.session.commit()

    return jsonify({'response': response_text})


@career_bp.route('/chat', methods=['POST'])
@login_required
def chat():
    """Free-form chat with Mistral AI about career topics."""
    user_message = request.json.get('message', '').strip()
    if not user_message:
        return jsonify({'error': 'Message is required.'}), 400

    db.session.add(ChatHistory(user_id=current_user.id, role='user', message=user_message))
    assistant_reply = get_career_advice(user_message)
    db.session.add(ChatHistory(user_id=current_user.id, role='assistant', message=assistant_reply))
    db.session.commit()

    return jsonify({'reply': assistant_reply})
