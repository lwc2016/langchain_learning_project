from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field


class CalculatorInput(BaseModel):
    x: int = Field(description="第一个数值")
    y: int = Field(description="第二个数值")


def multiply(x: int, y: int) -> int:
    """Multiply two numbers."""
    return x * y


calculator = StructuredTool.from_function(
    func=multiply,
    name="calculator",
    description="Multiply two numbers",
    args_schema=CalculatorInput,
    return_direct=True
)

print(calculator.name)
print(calculator.description)
print(calculator.args)
print(calculator.args_schema)

res = calculator.invoke({"x": 4, "y": 5})
print(res)
