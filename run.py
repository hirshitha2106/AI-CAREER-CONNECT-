"""
AI Career Connect — Application Entry Point
Run this file to start the Flask development server.
"""

import os
from app import create_app
from config import config_by_name

config_name = os.getenv('FLASK_ENV', 'development')

# Fall back to 'production' if the value isn't a valid config key
if config_name not in config_by_name:
    config_name = 'production'

app = create_app(config_name)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

