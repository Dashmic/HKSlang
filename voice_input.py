"""Voice input using Hugging Face Inference Providers (OpenAI-compatible)."""
import os
import tempfile
from openai import OpenAI

def get_hf_client():
    token = os.getenv("HF_TOKEN")
    if not token:
        return None
    return OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=token,
    )


def transcribe_audio(audio_bytes: bytes, language: str = "zh") -> str:
    """
    Transcribe audio bytes using Hugging Face Inference Providers (Whisper).
    Returns the recognized text or an error message starting with "ERROR:".
    """
    client = get_hf_client()
    if client is None:
        return "ERROR: 未设置 HF_TOKEN，无法使用语音识别。"

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        with open(tmp_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="openai/whisper-large-v3",
                file=audio_file,
                language=language if language in ("zh", "en", "yue") else None,
            )
        text = transcript.text.strip()
        return text or "（未能识别到语音，请重试）"
    except Exception as e:
        return f"ERROR: 识别失败：{e}"
    finally:
        if tmp_path:
            try:
                os.unlink(tmp_path)
            except Exception:
                pass


def is_sensevoice_ready() -> bool:
    return get_hf_client() is not None
