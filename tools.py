import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from schemas import Order

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def extract_order_info(text: str):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",

        messages=[
            {
                "role": "system",
                "content": "你是订单信息提取助手"
            },
            {
                "role": "user",
                "content": f"""
                从下面文本提取订单信息：

                {text}

                如果缺失字段，返回空字符串。
                """
            }
        ],

        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "order_schema",
                "schema": Order.model_json_schema()
            }
        }
    )

    result = response.choices[0].message.content

    return json.loads(result)