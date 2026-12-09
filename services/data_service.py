
import sqlite3
import re
import pandas as pd
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "database" / "demo.db"


def import_dataframe(df: pd.DataFrame, table_name: str = "uploaded_data"):
    """
    将 Pandas DataFrame 导入 SQLite。

    默认使用 uploaded_data 表。
    """

    if df is None or df.empty:
        raise ValueError("没有可导入的数据。")

    if not table_name.replace("_", "").isalnum():
        raise ValueError("数据表名称不合法。")

    # 清理列名
    df = df.copy()

    columns = [str(col).strip() for col in df.columns]

    if any(not col for col in columns):
        raise ValueError("存在空字段名称。")

    if len(columns) != len(set(columns)):
        raise ValueError("存在重复字段名称，请先修改文件表头。")

    df.columns = columns

    # 写入 SQLite
    conn = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

    finally:
        conn.close()

    return {
        "table_name": table_name,
        "row_count": len(df),
        "columns": columns
    }
