from pydantic import BaseModel
from dotenv import load_dotenv, find_dotenv
import os
load_dotenv(find_dotenv())

class ModelConfig(BaseModel):
    model: str
    model_provider: str


model_configs = {
    "deepseek": ModelConfig(model="deepseek-chat", model_provider="deepseek"),
    "openai": ModelConfig(model="gpt-4o-mini", model_provider="openai")
}

model_key = os.getenv("MODEL_KEY") or "deepseek"

model_config = model_configs.get(model_key)
