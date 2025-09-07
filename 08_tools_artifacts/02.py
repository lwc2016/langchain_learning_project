from typing import List, Tuple
from langchain_core.tools import BaseTool
import random


class GenerateRandomFloats(BaseTool):
    name: str = "generate_random_floats"
    description: str = "Generate size random floats in the range [min, max]."
    response_format: str = "content_and_artifact"

    digits: int = 2

    def _run(self, start: float, end: float, size: int) -> Tuple[str, List[float]]:
        range_ = start - end
        array = [
            round(start + (range_ * random.random()), ndigits=self.digits)
            for _ in range(size)
        ]
        content = f"Generated {size} floats in [{start}, {end}], rounded to {self.digits} decimals."
        return content, array


rand_gen = GenerateRandomFloats(digits=4)

res = rand_gen.invoke(
    {
        "name": "generate_random_floats",
        "args": {"start": 0.1, "end": 3.3333, "size": 3},
        "id": "123",
        "type": "tool_call",
    }
)
print(res)
