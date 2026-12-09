from services.ollama_service import generate_sql
from services.sql_service import execute_sql

question = "各区域销售额分别是多少？"

try:
    # 第一步：AI 生成 SQL
    print("用户问题：")
    print(question)

    print("\n正在生成 SQL...")

    sql = generate_sql(question)

    print("\nAI 生成的 SQL：")
    print(sql)

    # 第二步：执行 SQL
    print("\n正在查询数据库...")

    result = execute_sql(sql)

    # 第三步：展示结果
    print("\n查询成功！")
    print("查询字段：", result["columns"])

    for row in result["rows"]:
        print(row)

except Exception as e:
    print("\n执行失败：", e)