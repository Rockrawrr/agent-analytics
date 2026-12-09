
import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "qwen3:4b"


def generate_sql(
    question: str,
    table_name: str = "sales",
    columns: list = None
) -> str:
    """
    根据用户问题和动态数据表结构生成 SQL。
    """

    # 原有销售表结构，兼容旧功能
    if columns is None:
        columns = [
            "id",
            "date",
            "region",
            "product",
            "quantity",
            "unit_price"
        ]

    schema = {
        "table_name": table_name,
        "columns": columns
    }

    prompt = f"""
你是一名专业的 SQLite 数据分析助手。

当前数据库表结构：

{json.dumps(schema, ensure_ascii=False, indent=2)}

用户的问题：
{question}

请根据当前数据表生成一条 SQLite 查询语句。

要求：
1. 只能生成 SELECT 查询。
2. 只能查询上面指定的数据表。
3. 只能使用表结构中存在的字段。
4. 禁止 INSERT、UPDATE、DELETE、DROP、CREATE 等操作。
5. 不要生成 Python 代码。
6. 不要解释 SQL。
7. 只输出 SQL 语句，不要使用 Markdown 代码块。
8. 默认最多返回 100 条记录。
9. 如果字段名称包含中文或特殊字符，请使用双引号包裹字段名称。

SQL：
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        return response.json()["response"].strip()

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Ollama 调用失败：{e}")
