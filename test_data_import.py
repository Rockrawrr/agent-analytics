
import pandas as pd

from services.data_service import import_dataframe
from services.sql_service import execute_sql


# 模拟用户上传的数据
df = pd.DataFrame({
    "日期": ["2026-01-01", "2026-01-02", "2026-01-03"],
    "区域": ["华南", "华东", "华北"],
    "产品": ["手机", "电脑", "平板"],
    "销售额": [12000, 18000, 9000]
})

# 导入数据库
result = import_dataframe(df)

print("数据导入成功！")
print(result)

# 查询刚刚导入的数据
query_result = execute_sql(
    """
    SELECT 区域, SUM(销售额) AS 总销售额
    FROM uploaded_data
    GROUP BY 区域
    """
)

print("\n数据库查询结果：")

for row in query_result["rows"]:
    print(row)
