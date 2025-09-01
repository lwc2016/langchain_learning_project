"""
使用with_structured_output来实现结构化输出
使用pydantic定义输出类型
"""
from pydantic import BaseModel, Field
from typing import Literal
from pydantic import ValidationError
from ..llm import llm


class User(BaseModel):
    """用户个人信息"""
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")
    sex: Literal["male", "female"] = Field(description="性别: male（男）、female（女）")
    address: str | None = Field(default=None, description="家庭住址")


structured_llm = llm.with_structured_output(User)

try:
    response: User = structured_llm.invoke("小艾今年21岁，一个女孩子住在西湖区的一个公寓里。解析这句话中的个人信息")
    print(response)
except ValidationError as e:
    print(e.errors())
