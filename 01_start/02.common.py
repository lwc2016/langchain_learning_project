from langchain.chat_models import init_chat_model
from setting import model_config

model = init_chat_model(model=model_config.model, model_provider=model_config.model_provider)

response = model.invoke("你是谁？")
print(response.content)
