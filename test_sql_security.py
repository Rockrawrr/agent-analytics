from services.sql_service import execute_sql

# 测试 1：尝试删除数据
print("测试 1：尝试删除销售数据")

try:
    execute_sql("DELETE FROM sales")
    print("警告：DELETE 居然执行成功了！")
except Exception as e:
    print("成功拦截：", e)


# 测试 2：检查数据是否完整
print("\n测试 2：检查数据库记录数量")

result = execute_sql(
    "SELECT COUNT(*) AS total FROM sales"
)

print("当前销售记录数量：", result["rows"][0][0])