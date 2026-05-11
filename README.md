# Colab Qwen3-TTS FastAPI Bundle

This bundle runs **Qwen3-TTS 0.6B CustomVoice** on Google Colab, exposes a FastAPI server, and includes a clean browser UI.

Default port:

```text
7813
```

Default hostname for Tailscale:

```text
colab-qwen-tts
```

## Important security note

Do not commit a real `TAILSCALE_AUTH_KEY` to GitHub.

Use a fresh temporary or ephemeral Tailscale auth key inside Colab only. If a key was pasted in chat, treat it as exposed and revoke it in Tailscale admin, then create a new one.

## Files

```text
app/main.py                         FastAPI backend
app/model_loader.py                 Qwen3-TTS model loader
app/normalizer.py                   Text pronunciation cleanup
frontend/index.html                 Beautiful single-page web UI
scripts/install_tailscale_colab.sh  Tailscale install/start script for Colab
scripts/run_colab.py                Starts Uvicorn server
scripts/colab_start_here.py         Copy-paste Colab guide
cli/test_tts.py                     Command-line API tester
.env.example                        Safe environment template
requirements.txt                    Python dependencies
```

## Colab quick start after pushing to GitHub

Replace the Git URL with your repo.

```python
!git clone https://github.com/YOUR_USERNAME/colab-qwen-tts.git
%cd colab-qwen-tts
```

Install dependencies:

```python
!pip install -r requirements.txt
!apt-get update -qq && apt-get install -y sox
```

Set runtime env inside Colab:

```python
import os

os.environ["PORT"] = "7813"
os.environ["TAILSCALE_HOSTNAME"] = "colab-qwen-tts"
os.environ["TAILSCALE_AUTH_KEY"] = "PASTE_FRESH_EPHEMERAL_KEY_HERE"
```

Start Tailscale:

```python
!bash scripts/install_tailscale_colab.sh
```

Run server:

```python
!python scripts/run_colab.py
```

Open from your Tailscale machine:

```text
http://colab-qwen-tts:7813/
```

Health check:

```text
http://colab-qwen-tts:7813/api/health
```

## API usage

Endpoint:

```text
POST /api/tts
```

JSON body:

```json
{
  "text": "Hello from Colab Qwen three text to speech.",
  "language": "English",
  "speaker": "serena",
  "instruct": "Speak with a beautiful, warm, clear female voice. Natural and friendly.",
  "filename": "hello_test"
}
```

Response:

```json
{
  "status": "success",
  "file": "hello_test.wav",
  "url": "/outputs/hello_test.wav",
  "sample_rate": 24000,
  "speaker": "serena",
  "language": "English"
}
```

## CLI test from Windows or Linux

```bash
python cli/test_tts.py --url http://colab-qwen-tts:7813/api/tts --text "Hello from CLI through Tailscale." --speaker serena --filename windows_test
```

## Supported speakers seen in your Colab test

```text
aiden, dylan, eric, ono_anna, ryan, serena, sohee, uncle_fu, vivian
```

Good female-style tests:

```text
serena
vivian
sohee
ono_anna
```

Good English male-style tests:

```text
ryan
aiden
```

## Supported languages

```text
Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian
```

Khmer is not in the official language list. For Khmer, keep Kokoro or another Khmer-capable TTS as fallback.

## Frontend ideas already added

- GPU/CPU health badge
- Speaker dropdown
- Language dropdown
- Voice instruction field
- Soft girl / tutorial / excited / calm presets
- Audio playback
- JSON result viewer
- Output WAV link support
- CORS enabled for web/CLI testing

## Recommended future additions

- Queue system so only one generation runs at a time
- SQLite history table for text, speaker, instruction, output path, duration, and generation time
- API key protection before exposing beyond private Tailscale
- Auto fallback: Qwen3-TTS on Colab first, Kokoro local second
- Download button and file history list in frontend
