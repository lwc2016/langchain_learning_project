from langchain_core.tools import tool
from typing import List, Tuple
import random


@tool(response_format="content_and_artifact")
def generate_random_ints(start: int, end: int, size: int) -> Tuple[str, List[int]]:
    """Generate size random ints in the range [min, max]."""
    array = [random.randint(start, end) for _ in range(size)]
    content = f"Successfully generated array of {size} random ints in [{start}, {end}]."
    return content, array


res = generate_random_ints.invoke({"start": 0, "end": 10, "size": 10})
print(res)

res2 = generate_random_ints.invoke({
    "name": "generate_random_ints",
    "args": {"start": 0, "end": 9, "size": 10},
    "id": "123",  # required
    "type": "tool_call",  # required
})
print(res2)