"""
@tool 装饰器
"""
from pydantic import BaseModel, Field
from langchain_core.tools import tool


class CalculatorInput(BaseModel):
    x: int = Field(description="第一个数值")
    y: int = Field(description="第二个数值")


@tool("multiplication-tool", args_schema=CalculatorInput, return_direct=True)
def multiply(x: int, y: int) -> int:
    """Multiply two numbers."""
    return x * y


print(multiply.name)
print(multiply.description)
print(multiply.args_schema)
print(multiply.args)
print(multiply.return_direct)

res = multiply.invoke({"x": 3, "y": 4})
print(res)
