from langchain_core.tools import StructuredTool
import asyncio

def multiply(x: int, y: int) -> int:
    """Multiply two numbers"""
    return x * y


async def amultiply(x: int, y: int) -> int:
    """Multiply two numbers"""
    return x * y * 2

calculator = StructuredTool.from_function(func=multiply, coroutine=amultiply)


# 同步方法
res = calculator.invoke({"x": 3, "y": 4})
print(res)


# 异步方法
async def main():
    res2 = await calculator.ainvoke({"x": 4, "y": 5})
    print(res2)


asyncio.run(main())
