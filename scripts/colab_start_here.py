# Copy this into Colab cells after cloning the repo.

# 1) Install dependencies
# !pip install -r requirements.txt
# !apt-get update -qq && apt-get install -y sox

# 2) Set environment variables in Colab only. Do not commit real keys.
# import os
# os.environ["PORT"] = "7813"
# os.environ["TAILSCALE_HOSTNAME"] = "colab-qwen-tts"
# os.environ["TAILSCALE_AUTH_KEY"] = "PASTE_FRESH_EPHEMERAL_KEY_HERE"

# 3) Optional: install/start Tailscale
# !bash scripts/install_tailscale_colab.sh

# 4) Run app
# !python scripts/run_colab.py
