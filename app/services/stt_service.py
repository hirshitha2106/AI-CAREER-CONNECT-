"""
Speech-to-Text Service — converts audio files to text.
Uses the SpeechRecognition library with Google's free web API as default.
"""

import speech_recognition as sr
from pydub import AudioSegment
import os


def transcribe_audio(filepath: str, language: str = 'en-US') -> str:
    """
    Transcribe an audio file to text.

    Supports WAV natively. Other formats (MP3, WEBM, OGG) are
    auto-converted to WAV via pydub (requires ffmpeg installed).
    """
    recognizer = sr.Recognizer()

    # Convert non-WAV formats to WAV
    wav_path = filepath
    if not filepath.lower().endswith('.wav'):
        audio = AudioSegment.from_file(filepath)
        wav_path = filepath.rsplit('.', 1)[0] + '.wav'
        audio.export(wav_path, format='wav')

    try:
        with sr.AudioFile(wav_path) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data, language=language)
            return text
    finally:
        # Clean up temp WAV if we created one
        if wav_path != filepath and os.path.exists(wav_path):
            os.remove(wav_path)
