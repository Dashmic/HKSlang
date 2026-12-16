"""Voice input using Hugging Face Inference API (Whisper)."""
import os
import tempfile
import requests

HF_API_URL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3"
HF_TOKEN = os.getenv("HF_TOKEN")

def transcribe_audio(audio_bytes: bytes, language: str = "zh") -> str:
    """
    Transcribe audio bytes using Hugging Face Whisper Inference API.
    Returns the recognized text or an error message starting with "ERROR:".
    """
    if not HF_TOKEN:
        return "ERROR: 未设置 HF_TOKEN，无法使用语音识别。"

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    try:
        response = requests.post(
            HF_API_URL,
            headers=headers,
            data=audio_bytes,
            timeout=60,
        )
        if response.status_code == 200:
            result = response.json()
            text = result.get("text", "").strip()
            return text or "（未能识别到语音，请重试）"
        else:
            return f"ERROR: Hugging Face 返回 {response.status_code}：{response.text[:200]}"
    except Exception as e:
        return f"ERROR: 识别失败：{e}"


def is_sensevoice_ready() -> bool:
    return bool(HF_TOKEN)
