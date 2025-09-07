"""
@tool 装饰器
"""
from langchain_core.tools import tool


@tool(parse_docstring=True)
def foo(bar: str, baz: int) -> str:
    """The foo

    Args:
        bar: The bar
        baz: The baz
    """
    return bar


print(foo.args_schema.model_json_schema())
