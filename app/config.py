import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    model_name: str = os.getenv("MODEL_NAME", "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice")
    default_language: str = os.getenv("DEFAULT_LANGUAGE", "English")
    default_speaker: str = os.getenv("DEFAULT_SPEAKER", "serena")
    default_instruct: str = os.getenv(
        "DEFAULT_INSTRUCT",
        "Speak clearly with a beautiful, warm, natural voice. Medium speed.",
    )
    output_dir: str = os.getenv("OUTPUT_DIR", "outputs")
    port: int = int(os.getenv("PORT", "7813"))

settings = Settings()
