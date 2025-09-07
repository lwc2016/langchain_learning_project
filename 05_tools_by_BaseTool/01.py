from typing import Optional
from langchain_core.callbacks import AsyncCallbackManagerForToolRun, CallbackManagerForToolRun
from langchain_core.tools import BaseTool
from langchain_core.tools.base import ArgsSchema
from pydantic import BaseModel, Field


class CalculatorInput(BaseModel):
    x: int = Field(description="第一个数值")
    y: int = Field(description="第二个数值")


class CustomCalculatorTool(BaseTool):
    name: str = "calculator"
    description: str = "useful for when you need to answer questions about math"
    args_schema: Optional[ArgsSchema] = CalculatorInput
    return_direct: bool = True

    def _run(self, x: int, y: int, run_manager: Optional[CallbackManagerForToolRun] = None) -> int:
        """Use the tool"""
        return x * y

    async def _arun(self, x: int, y: int, run_manager: Optional[AsyncCallbackManagerForToolRun] = None) -> int:
        """Use the tool asynchronously."""

        return self._run(x, y, run_manager=run_manager.get_sync())


multiply = CustomCalculatorTool()
print(multiply.name)
print(multiply.description)
print(multiply.args)
print(multiply.args_schema)

print(multiply.invoke({"x": 3, "y": 4}))
