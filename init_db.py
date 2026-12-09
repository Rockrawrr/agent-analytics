
import sqlite3
import random
from pathlib import Path

# 数据库保存位置
DB_PATH = Path(__file__).parent / "database" / "demo.db"

# 模拟销售数据
regions = ["华南", "华东", "华北", "西南", "华中"]
products = ["笔记本电脑", "手机", "平板电脑", "显示器", "键盘"]

# 创建数据库
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 创建销售表
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    region TEXT NOT NULL,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL
)
""")

# 清空旧数据，方便重复运行
cursor.execute("DELETE FROM sales")

# 生成模拟数据
sales_data = []

for _ in range(200):
    year = 2026
    month = random.randint(1, 11)
    day = random.randint(1, 28)

    date = f"{year}-{month:02d}-{day:02d}"
    region = random.choice(regions)
    product = random.choice(products)
    quantity = random.randint(1, 20)
    unit_price = random.choice([299, 599, 1299, 2999, 4999])

    sales_data.append((
        date,
        region,
        product,
        quantity,
        unit_price
    ))

# 批量写入
cursor.executemany("""
INSERT INTO sales (date, region, product, quantity, unit_price)
VALUES (?, ?, ?, ?, ?)
""", sales_data)

conn.commit()

# 验证数据
cursor.execute("SELECT COUNT(*) FROM sales")
count = cursor.fetchone()[0]

conn.close()

print(f"数据库创建成功！")
print(f"数据库位置：{DB_PATH}")
print(f"销售记录数量：{count}")
