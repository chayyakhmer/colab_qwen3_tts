import argparse
import requests

parser = argparse.ArgumentParser(description="Test Colab Qwen3-TTS API")
parser.add_argument("--url", default="http://127.0.0.1:7813/api/tts")
parser.add_argument("--text", default="Hello from the command line. This is Qwen three text to speech.")
parser.add_argument("--speaker", default="serena")
parser.add_argument("--language", default="English")
parser.add_argument("--instruct", default="Speak with a beautiful, warm, clear female voice. Natural and friendly.")
parser.add_argument("--filename", default="cli_test")
args = parser.parse_args()

payload = {
    "text": args.text,
    "speaker": args.speaker,
    "language": args.language,
    "instruct": args.instruct,
    "filename": args.filename,
}

r = requests.post(args.url, json=payload, timeout=600)
print("Status:", r.status_code)
print(r.text)
r.raise_for_status()
