from langchain_core.tools import ToolException, StructuredTool


def get_weather(city: str) -> str:
    """Get weather for given city"""
    raise ToolException(f"Error: there is not city by the name of {city}")


get_weather_tool = StructuredTool.from_function(func=get_weather, handle_tool_error="There is no such city, but it's probably above 0K there!")
res = get_weather_tool.invoke({"city": "hz"})
print(res)