"""
Mistral AI Service — wraps the Mistral chat completions API.
"""

from flask import current_app
try:
    from mistralai.client import MistralClient
    from mistralai.models.chat_completion import ChatMessage
    USE_LEGACY_CLIENT = True
except ImportError:
    try:
        from mistralai.client import Mistral
        USE_LEGACY_CLIENT = False
    except ImportError:
        from mistralai import Mistral
        USE_LEGACY_CLIENT = False


def get_career_advice(prompt: str) -> str:
    """
    Send a prompt to the Mistral API and return the assistant's reply.
    Falls back to a friendly error message on failure.
    """
    api_key = current_app.config.get('MISTRAL_API_KEY', '')
    model = current_app.config.get('MISTRAL_MODEL', 'mistral-large-latest')

    if not api_key:
        return '[Mistral API key not configured — set MISTRAL_API_KEY in your .env file.]'

    try:
        if USE_LEGACY_CLIENT:
            client = MistralClient(api_key=api_key)
            messages = [
                ChatMessage(role='system', content='You are an expert career counsellor. Provide actionable, data-driven career advice.'),
                ChatMessage(role='user', content=prompt)
            ]
            response = client.chat(model=model, messages=messages)
            return response.choices[0].message.content
        else:
            client = Mistral(api_key=api_key)
            response = client.chat.complete(
                model=model,
                messages=[
                    {'role': 'system', 'content': 'You are an expert career counsellor. Provide actionable, data-driven career advice.'},
                    {'role': 'user', 'content': prompt},
                ],
            )
            return response.choices[0].message.content
    except Exception as exc:
        return f'[Mistral API error: {exc}]'
