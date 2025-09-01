"""
使用with_structured_output来实现结构化输出
使用json schema定义输出类型
"""
from ..llm import llm

json_schema = {
    "title": "user",
    "type": "object",
    "description": "个人信息",
    "properties": {
        "name": {
            "type": "string",
            "description": "姓名"
        },
        "age": {
            "type": "integer",
            "description": "年龄",
        },
        "sex": {
            "type": "string",
            "enum": ["male", "female"],
            "description": "性别",
            "default": None,
        },
        "address": {
            "type": "string",
            "description": "住址。需要具体的地址，如果文中没有提到具体地址，则返回None",
            "default": None,
        }
    },
    "required": ["name", "age"],
}


structured_llm = llm.with_structured_output(json_schema)
response = structured_llm.invoke("小艾今年21岁，大学毕业和闺蜜一起合租。解析这句话中的个人信息")
print(response)

