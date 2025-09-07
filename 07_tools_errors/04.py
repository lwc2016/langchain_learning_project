from langchain_core.tools import ToolException, tool


@tool
def get_weather(city: str) -> str:
    """Get weather for given city"""
    raise ToolException(f"Error: there is not city by the name of {city}")


try:
    res = get_weather.invoke({"city": "hz"})
    print(res)
except ToolException as e:
    print(e)
