from langchain_core.tools import ToolException, StructuredTool


def get_weather(city: str) -> str:
    """Get weather for given city"""
    raise ToolException(f"Error: there is not city by the name of {city}")


def _handle_error(error: ToolException) -> str:
    return f"The following errors occurred during tool execution: `{error.args[0]}`"


get_weather_tool = StructuredTool.from_function(func=get_weather, handle_tool_error=_handle_error)
res = get_weather_tool.invoke({"city": "hz"})
print(res)
