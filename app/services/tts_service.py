"""
Text-to-Speech Service — converts text to an MP3 audio file.
Uses Google Text-to-Speech (gTTS).
"""

from gtts import gTTS


def synthesise_speech(text: str, output_path: str, language: str = 'en') -> str:
    """
    Convert *text* to speech and save as MP3 at *output_path*.
    Returns the output file path.
    """
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(output_path)
    return output_path
