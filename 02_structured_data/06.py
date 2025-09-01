"""
使用with_structured_output来实现结构化输出
通过给prompt提示词中加示例来提供输出的稳定性和准确性
"""
from langchain_core.prompts import ChatPromptTemplate
from typing import Literal
from pydantic import BaseModel, Field, ValidationError
from ..llm import llm


class User(BaseModel):
    """用户个人信息"""
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")
    sex: Literal["male", "female"] = Field(description="性别: male（男）、female（女）")
    address: str | None = Field(default=None, description="家庭住址。需要具体的住址，如果不是具体的地址，不要瞎写地址")


system = """
你的人物是提取个人信息，并以JSON格式返回。

这里有一些提取个人信息的例子：
example_user: 小张，男，30岁，家住福利新村
example_assistant: {{"name": "小张", "age": 30, "sex": "male", "address": "福利新村"}}

example_user: 小赵已经35岁了，还没有找男朋友，家人经常给她安排相亲
example_assistant: {{"name": "小赵", "age": 35, "sex": "female", "address": "未提供住址"}}

example_user: 小王出生2000年，刚刚大学毕业就遇到了白富美
example_assistant: {{"name": "小王", "age": 25, "sex": "male", "address": "未提供住址"}}
"""

prompt = ChatPromptTemplate.from_messages([("system", system), ("human", "{input}")])

structured_llm = llm.with_structured_output(User)

few_shot_structured_llm = prompt | structured_llm

try:
    response: User = few_shot_structured_llm.invoke({"input": "小艾2005年出生的，刚刚和男朋友分手，现在一个人独居"})
    print(response)
except ValidationError as e:
    print(e.errors())
