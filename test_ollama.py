
import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

payload = {
    "model": "qwen3:4b",
    "prompt": "请用中文回答：你是一名数据分析助手，请介绍你能做什么。",
    "stream": False
}

try:
    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    print("Ollama 连接成功！")
    print("\nAI 回答：")
    print(result["response"])

except requests.exceptions.RequestException as e:
    print("Ollama 连接失败：", e)
