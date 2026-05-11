import os
import time
import uuid
from pathlib import Path

import soundfile as sf
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.config import settings
from app.model_loader import get_device_info, load_model
from app.normalizer import normalize_tts_text

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
OUTPUT_DIR = BASE_DIR / settings.output_dir
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Colab Qwen3-TTS API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/outputs", StaticFiles(directory=str(OUTPUT_DIR)), name="outputs")

SUPPORTED_SPEAKERS = ["aiden", "dylan", "eric", "ono_anna", "ryan", "serena", "sohee", "uncle_fu", "vivian"]
SUPPORTED_LANGUAGES = ["Chinese", "English", "Japanese", "Korean", "German", "French", "Russian", "Portuguese", "Spanish", "Italian"]


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=4000)
    language: str = settings.default_language
    speaker: str = settings.default_speaker
    instruct: str = settings.default_instruct
    filename: str | None = None


@app.on_event("startup")
def startup() -> None:
    # Lazy enough for import, eager enough so first API call is not confusing.
    load_model()


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    index_path = FRONTEND_DIR / "index.html"
    if not index_path.exists():
        return HTMLResponse("<h1>Qwen3-TTS API is running</h1>")
    return HTMLResponse(index_path.read_text(encoding="utf-8"))


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "colab-qwen3-tts",
        "model": settings.model_name,
        "default_speaker": settings.default_speaker,
        "default_language": settings.default_language,
        "device": get_device_info(),
        "supported_speakers": SUPPORTED_SPEAKERS,
        "supported_languages": SUPPORTED_LANGUAGES,
    }


@app.post("/api/tts")
def generate_tts(req: TTSRequest) -> dict:
    speaker = req.speaker.lower().strip()
    if speaker not in SUPPORTED_SPEAKERS:
        raise HTTPException(
            status_code=400,
            detail={"error": "Unsupported speaker", "supported_speakers": SUPPORTED_SPEAKERS},
        )

    if req.language not in SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail={"error": "Unsupported language", "supported_languages": SUPPORTED_LANGUAGES},
        )

    safe_name = req.filename or f"qwen3_{uuid.uuid4().hex[:10]}"
    safe_name = "".join(c for c in safe_name if c.isalnum() or c in ("-", "_"))[:80]
    if not safe_name:
        safe_name = f"qwen3_{uuid.uuid4().hex[:10]}"

    text = normalize_tts_text(req.text)
    model = load_model()

    start = time.time()
    try:
        wavs, sr = model.generate_custom_voice(
            text=text,
            language=req.language,
            speaker=speaker,
            instruct=req.instruct,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    filename = f"{safe_name}.wav"
    path = OUTPUT_DIR / filename
    sf.write(str(path), wavs[0], sr)
    elapsed = round(time.time() - start, 3)

    return {
        "status": "success",
        "file": filename,
        "url": f"/outputs/{filename}",
        "sample_rate": sr,
        "speaker": speaker,
        "language": req.language,
        "seconds": elapsed,
        "device": get_device_info(),
    }
