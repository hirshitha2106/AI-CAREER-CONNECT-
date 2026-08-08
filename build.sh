#!/usr/bin/env bash
# Render build script
set -o errexit

# Install system dependencies (ffmpeg needed by pydub for audio processing)
apt-get update && apt-get install -y ffmpeg || echo "ffmpeg install skipped (may already be available)"

pip install --upgrade pip
pip install -r requirements.txt
