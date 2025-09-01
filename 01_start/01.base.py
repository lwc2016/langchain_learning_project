from langchain.chat_models import init_chat_model
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

# deepseek模型
# model = init_chat_model("deepseek-chat", model_provider="deepseek")

# openai模型
model = init_chat_model("gpt-4o-mini", model_provider="openai")

response = model.invoke("你是谁？")
print(response.content)
