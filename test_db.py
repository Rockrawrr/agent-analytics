
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "database" / "demo.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 查询总记录数
cursor.execute("SELECT COUNT(*) FROM sales")
print("销售记录总数：", cursor.fetchone()[0])

# 查询各区域销售额
cursor.execute("""
SELECT
    region,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC
""")

print("\n各区域销售额：")

for row in cursor.fetchall():
    print(f"{row[0]}：{row[1]:,.2f} 元")

conn.close()
