
from services.ollama_service import generate_sql
from services.sql_service import execute_sql

question = "各区域销售额分别是多少？"

# 上传数据的表结构
columns = ["日期", "区域", "产品", "销售额"]

# 让 AI 根据动态表结构生成 SQL
sql = generate_sql(
    question,
    table_name="uploaded_data",
    columns=columns
)

print("AI 生成的 SQL：")
print(sql)

# 执行查询
print("\n正在查询上传的数据...")

result = execute_sql(sql)

print("\n查询结果：")

for row in result["rows"]:
    print(row)
