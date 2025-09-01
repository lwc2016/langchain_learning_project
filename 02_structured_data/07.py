"""
Prompting and parsing model outputs directly
- PydanticOutputParser
"""
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from ..llm import llm


class Person(BaseModel):
    """个人信息"""
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")


class People(BaseModel):
    """人员信息列表"""
    people: list[Person]


# 设置parser
parser = PydanticOutputParser(pydantic_object=People)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer the user query. Wrap the output in `json` tags\n{format_instructions}"
    ),
    (
        "human",
        "{query}"
    )
]).partial(format_instructions=parser.get_format_instructions())

query = "Anna is 23 years old and she is 6 feet tall"

print(prompt.invoke({"query": query}).to_string())

chain = prompt | llm | parser

response = chain.invoke({"query": query})
print(response)
