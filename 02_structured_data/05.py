"""
使用with_structured_output来实现结构化输出
流式输出
"""
from typing import Literal, TypedDict, Annotated
from ..llm import llm

class User(TypedDict):
    """用户个人信息"""
    name: Annotated[str, "姓名"]
    age: Annotated[int, "年龄"]
    sex: Annotated[Literal["male", "female"], "性别: male（男）、female（女）"]
    address: Annotated[str | None, None, "家庭住址。具体的地址，如果没有提到住址，则返回None"]


structured_llm = llm.with_structured_output(User)

for chunk in structured_llm.stream("小艾今年21岁，大学毕业和闺蜜一起在浙江省杭州市西湖区文三西路文二新村合租。解析这句话中的个人信息"):
    print(chunk)
