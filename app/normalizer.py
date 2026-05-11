def normalize_tts_text(text: str) -> str:
    """Simple pronunciation cleanup before TTS generation."""
    replacements = {
        "CUDA": "Koo-duh",
        "GPU": "G P U",
        "CPU": "C P U",
        "API": "A P I",
        "CLI": "C L I",
        "TTS": "T T S",
        "Colab": "Co-lab",
        "Qwen": "Chwen",
        "FastAPI": "Fast A P I",
        "Uvicorn": "You-vee-corn",
        "Tailscale": "Tail-scale",
    }
    for key, value in replacements.items():
        text = text.replace(key, value)
    return text.strip()
