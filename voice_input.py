"""Voice input for Cantonese ASR using SenseVoiceSmall (recommended) or fallback.

SenseVoiceSmall (FunAudioLLM) is one of the best open-source models for
Hong Kong / Cantonese speech: it preserves colloquial characters (唔, 嘅, 係...)
and is lightweight + fast.
"""
import os
import tempfile

# Optional heavy dependency – only loaded if the user wants voice
try:
    from funasr import AutoModel
    from funasr.utils.postprocess_utils import rich_transcription_postprocess
    SENSEVOICE_AVAILABLE = True
except ImportError:
    SENSEVOICE_AVAILABLE = False
    AutoModel = None
    rich_transcription_postprocess = None

# Cache the model so we only load it once per process
_model_cache = None


def get_sensevoice_model():
    """Lazy-load SenseVoiceSmall and cache it."""
    global _model_cache
    if _model_cache is not None:
        return _model_cache

    if not SENSEVOICE_AVAILABLE:
        return None

    # Prefer CUDA if available, else CPU
    device = "cuda:0" if os.environ.get("CUDA_VISIBLE_DEVICES") else "cpu"
    try:
        print("[voice] Loading SenseVoiceSmall (first time may take 1-2 min)...")
        model = AutoModel(
            model="FunAudioLLM/SenseVoiceSmall",
            trust_remote_code=True,
            vad_kwargs={"max_single_segment_time": 30000},
            device=device,
            hub="hf",
        )
        _model_cache = model
        print("[voice] Model loaded and cached.")
        return model
    except Exception as e:
        print(f"[voice] Failed to load SenseVoice: {e}")
        return None


def transcribe_audio(audio_bytes: bytes, language: str = "yue") -> str:
    """
    Transcribe audio bytes (WAV) to Cantonese text.
    Returns the recognized text or an error message starting with "ERROR:".
    """
    if not SENSEVOICE_AVAILABLE:
        return (
            "ERROR: 语音识别需要安装 funasr。请运行：\n"
            "pip install funasr modelscope\n"
            "然后重启应用。推荐模型：SenseVoiceSmall（粤语准确度高）。"
        )

    model = get_sensevoice_model()
    if model is None:
        return "ERROR: 无法加载 SenseVoice 模型，请检查网络或依赖。"

    tmp_path = None
    try:
        # Write to temp file because funasr prefers a path for some formats
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        res = model.generate(
            input=tmp_path,
            cache={},
            language=language,  # "yue" for Cantonese, "auto" also works
            use_itn=True,
            batch_size_s=60,
        )
        text = rich_transcription_postprocess(res[0]["text"])
        # Clean up common tags
        text = text.replace("<|yue|>", "").replace("<|zh|>", "").replace("<|en|>", "").strip()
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
    return SENSEVOICE_AVAILABLE
