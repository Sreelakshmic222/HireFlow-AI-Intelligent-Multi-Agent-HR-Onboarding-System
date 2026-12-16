
import os
from dotenv import load_dotenv
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

api_key = os.getenv("NVIDIA_NIM_API_KEY")
base_url = os.getenv("NVIDIA_NIM_BASE_URL")
model_id = os.getenv("NVIDIA_NIM_MODEL")

if not api_key:
    raise ValueError("NVIDIA_NIM_API_KEY is missing")

if not model_id:
    raise ValueError("NVIDIA_NIM_MODEL is missing")

if not base_url:
    raise ValueError("NVIDIA_NIM_BASE_URL is missing")

NVIDIA_MODEL = LiteLlm(
    model=f"openai/{model_id}",
    api_base=base_url,
    api_key=api_key
)
