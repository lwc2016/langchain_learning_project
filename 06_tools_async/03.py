from langchain_core.tools import BaseTool
from langchain_core.tools.base import ArgsSchema
from langchain_core.callbacks import AsyncCallbackManagerForToolRun, CallbackManagerForToolRun
from pydantic import BaseModel, Field
import asyncio


class CalculatorInput(BaseModel):
    x: int = Field(description="第一个值")
    y: int = Field(description="第二个值")


class CustomCalculatorTool(BaseTool):
    name: str = "Calculator"
    description: str = "useful for when you need to answer questions about math"
    args_schema: ArgsSchema | None = CalculatorInput
    return_direct: bool = True

    def _run(self, x: int, y: int, run_manager: CallbackManagerForToolRun | None = None) -> int:
        """Use the tool."""
        return x * y

    async def _arun(self, x: int, y: int, run_manager: AsyncCallbackManagerForToolRun | None = None) -> int:
        """Use the tool asynchronously."""
        return x * y * 2


multiply = CustomCalculatorTool()

res = multiply.invoke({"x": 3, "y": 4})
asyncio.run(multiply.ainvoke({"x": 4, "y": 5}))
