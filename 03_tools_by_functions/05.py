from langchain_core.tools import StructuredTool
import asyncio


def multiply(x: int, y: int) -> int:
    """Multiple two numbers"""
    return x * y


async def amultiply(x: int, y: int) -> int:
    """Multiple two numbers"""
    return x * y


calculator = StructuredTool.from_function(func=multiply, coroutine=amultiply)

print(calculator.name)
print(calculator.description)
print(calculator.args)
print(calculator.args_schema)

res = calculator.invoke({'x': 3, 'y': 4})
print(res)


async def main():
    res2 = await calculator.ainvoke({'x': 5, 'y': 6})
    print(res2)

asyncio.run(main())
