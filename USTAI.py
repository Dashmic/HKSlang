import os
from openai import OpenAI

HKUST_API_KEY = os.getenv("HKUST_API_KEY", "fc3ae11860214eab9fef56c00e9ea900")
BASE_URL = "https://hkust.azure-api.net/hkust-genai/v1"
DEFAULT_MODEL = "gpt-4o-mini"

client = OpenAI(
    base_url=BASE_URL,
    api_key=HKUST_API_KEY,
    default_headers={"api-key": HKUST_API_KEY},
)

def ask_ai(prompt: str, system: str = "You are SlangHK, a Cantonese slang assistant.", model: str = DEFAULT_MODEL, temperature: float = 0.3) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
    )
    return response.choices[0].message.content
