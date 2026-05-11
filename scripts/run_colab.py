"""Run inside Colab after installing requirements.

Minimal use:
    !python scripts/run_colab.py
"""
import os
import subprocess

port = os.getenv("PORT", "7813")

cmd = [
    "python", "-m", "uvicorn",
    "app.main:app",
    "--host", "0.0.0.0",
    "--port", port,
]

print("Starting Qwen3-TTS API on port", port)
subprocess.run(cmd, check=True)
