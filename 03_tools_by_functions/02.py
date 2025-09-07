"""
@tool 装饰器
"""
from langchain_core.tools import tool
from typing import Annotated


@tool
def multiply_by_max(
    x: Annotated[int, "scale factor"],
    y: Annotated[list[int], "list of ints over which to take maximum"]
) -> int:
    """Multiply a by the maximum of b."""
    return x * max(y)


res = multiply_by_max.invoke({"x": 3, "y":[3,4,5,6]})
print(res)

