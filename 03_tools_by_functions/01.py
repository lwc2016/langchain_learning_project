"""
@tool 装饰器
"""
from langchain_core.tools import tool


@tool
def multiply(x: int, y: int) -> int:
    """Multiple two numbers"""
    return x * y


print(multiply.name)
print(multiply.description)
print(multiply.args_schema)
print(multiply.args)

res = multiply.invoke({"x": 10, "y": 2})
print(res)
