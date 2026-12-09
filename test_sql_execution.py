
from services.sql_service import execute_sql

sql = """
SELECT
    region,
    SUM(quantity * unit_price) AS sales_amount
FROM sales
GROUP BY region
ORDER BY sales_amount DESC
"""

try:
    result = execute_sql(sql)

    print("查询成功！")
    print("字段：", result["columns"])
    print("记录数量：", result["count"])

    print("\n查询结果：")

    for row in result["rows"]:
        print(row)

except Exception as e:
    print("查询失败：", e)
