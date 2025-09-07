from langchain_core.tools import tool
import asyncio


@tool
def multiply(x: int, y: int) -> int:
    """Multiply two numbers"""
    return x * y


# 同步调用
res = multiply.invoke({"x": 3, "y": 4})
print(res)


async def main():
    # 异步调用
    res2 = await multiply.ainvoke({"x": 4, 'y': 5})
    print(res2)

asyncio.run(main())
