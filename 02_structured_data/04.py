"""
使用with_structured_output来实现结构化输出
在多个模型对象中选择合适模型输出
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
    address: str | None = Field(default=None, description="住址。如果没有提到具体地址，则返回None")


class Dog(BaseModel):
    """狗狗信息"""
    name: str = Field(description="狗狗名字")
    isBite: bool = Field(description="是否咬人")


class FinalResponse(BaseModel):
    final_output: User | Dog


structured_llm = llm.with_structured_output(FinalResponse)

try:
    # response = structured_llm.invoke("小艾今年21岁，一个女孩子住在西湖区的一个公寓里。解析这句话中的个人信息")
    response = structured_llm.invoke("小艾养的狗狗豆豆很凶的，经常咬人。解析这句话中狗狗信息")
    print(response.final_output)
except ValidationError as e:
    print(e.errors())
