"""
Voice Blueprint — Speech-to-Text and Text-to-Speech endpoints.
"""

import os
from flask import Blueprint, request, jsonify, send_file, current_app
from flask_login import login_required
from app.services.stt_service import transcribe_audio
from app.services.tts_service import synthesise_speech

voice_bp = Blueprint('voice', __name__, url_prefix='/voice')


@voice_bp.route('/stt', methods=['POST'])
@login_required
def speech_to_text():
    """Accept an audio file upload and return the transcribed text."""
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file provided.'}), 400

    audio_file = request.files['audio']
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)

    filepath = os.path.join(upload_dir, audio_file.filename)
    audio_file.save(filepath)

    try:
        text = transcribe_audio(filepath)
        return jsonify({'text': text})
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)


@voice_bp.route('/tts', methods=['POST'])
@login_required
def text_to_speech():
    """Accept text and return an MP3 audio file."""
    text = request.json.get('text', '').strip()
    if not text:
        return jsonify({'error': 'Text is required.'}), 400

    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    output_path = os.path.join(upload_dir, 'tts_output.mp3')

    try:
        synthesise_speech(text, output_path)
        return send_file(output_path, mimetype='audio/mpeg', as_attachment=True,
                         download_name='speech.mp3')
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500
