import threading
from typing import Any

import torch
from qwen_tts import Qwen3TTSModel

from app.config import settings

_model: Any = None
_model_lock = threading.Lock()


def get_device_info() -> dict:
    cuda = torch.cuda.is_available()
    return {
        "cuda": cuda,
        "gpu": torch.cuda.get_device_name(0) if cuda else None,
        "torch": torch.__version__,
        "cuda_version": torch.version.cuda,
    }


def load_model() -> Any:
    global _model
    if _model is not None:
        return _model

    with _model_lock:
        if _model is not None:
            return _model

        cuda = torch.cuda.is_available()
        device_map = "cuda:0" if cuda else "cpu"
        dtype = torch.bfloat16 if cuda else torch.float32

        print(f"Loading {settings.model_name} on {device_map}...")
        _model = Qwen3TTSModel.from_pretrained(
            settings.model_name,
            device_map=device_map,
            dtype=dtype,
        )
        print("Model loaded.")
        return _model
