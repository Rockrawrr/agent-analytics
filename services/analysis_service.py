
import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "qwen3:4b"


def explain_data(question: str, columns: list, rows: list) -> str:
    """
    根据用户问题和真实查询结果生成数据分析说明。
    """

    data = [
        dict(zip(columns, row))
        for row in rows
    ]

    prompt = f"""
你是一名专业的商业数据分析师。

请根据用户的问题和数据库真实查询结果进行分析。

用户问题：
{question}

查询结果：
{json.dumps(data, ensure_ascii=False, indent=2)}

要求：
1. 只能根据提供的数据得出结论。
2. 指出重要的数据特征和差异。
3. 如果可以，计算最高值、最低值及差距。
4. 不要编造数据或原因。
5. 使用清晰、简洁的中文。
6. 给出一条值得进一步调查的分析建议。

请输出数据分析报告：
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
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
        raise RuntimeError(f"AI 数据解读失败：{e}")
