from services.analysis_service import explain_data
from services.sql_service import execute_sql

question = "各区域销售额分别是多少？"

sql = """
SELECT
    region,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC
"""

result = execute_sql(sql)

analysis = explain_data(
    question,
    result["columns"],
    result["rows"]
)

print("AI 数据分析报告：")
print(analysis)