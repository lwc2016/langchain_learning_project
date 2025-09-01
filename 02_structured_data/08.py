from langchain_core.messages import AIMessage
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from ..llm import llm

import json
import re


class Person(BaseModel):
    """个人信息"""
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")


class People(BaseModel):
    """所有人员信息"""
    people: list[Person]


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Answer the user query. Output your answer as JSON that  "
            "matches the given schema: \`\`\`json\n{schema}\n\`\`\`. "
            "Make sure to wrap the answer in \`\`\`json and \`\`\` tags",
        ),
        ("human", "{query}"),
    ]
).partial(schema=People.model_json_schema())


def extract_json(message: AIMessage):
    text = message.content
    print(text)
    pattern = r"\`\`\`json(.*?)\`\`\`"
    print(pattern)

    matches = re.findall(pattern, text, re.DOTALL)

    try:
        return [json.loads(match.strip()) for match in matches]
    except Exception:
        raise ValueError(f"Failed to parse: {message}")


query = "Anna is 23 years old and she is 6 feet tall"
print(prompt.format_prompt(query=query).to_string())


chain = prompt | llm | extract_json
response = chain.invoke({"query": query})
print(response)

