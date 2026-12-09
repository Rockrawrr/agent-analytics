
from services.ollama_service import generate_sql

question = "各区域销售额分别是多少？"

try:
    sql = generate_sql(question)

    print("用户问题：")
    print(question)

    print("\nAI 生成的 SQL：")
    print(sql)

except Exception as e:
    print("生成失败：", e)
