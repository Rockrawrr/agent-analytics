
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "database" / "demo.db"

MAX_ROWS = 100


def _authorizer(action, arg1, arg2, database, source):
    """
    SQLite 数据库操作权限控制。
    只允许查询，不允许修改数据或结构。
    """

    allowed_actions = {
        sqlite3.SQLITE_SELECT,
        sqlite3.SQLITE_READ,
        sqlite3.SQLITE_FUNCTION,
    }

    if action in allowed_actions:
        return sqlite3.SQLITE_OK

    return sqlite3.SQLITE_DENY


def execute_sql(sql: str):
    """
    安全执行只读 SQL 查询。
    """

    if not sql or not sql.strip():
        raise ValueError("SQL 不能为空")

    # 只读方式打开数据库
    db_uri = f"{DB_PATH.as_uri()}?mode=ro"

    conn = sqlite3.connect(
        db_uri,
        uri=True,
        timeout=5
    )

    try:
        conn.execute("PRAGMA query_only = ON")
        
        conn.set_authorizer(_authorizer)
        
        cursor = conn.execute(sql)

        # 只允许查询语句
        if cursor.description is None:
            raise ValueError("只允许执行 SELECT 查询")

        columns = [item[0] for item in cursor.description]

        rows = cursor.fetchmany(MAX_ROWS + 1)

        if len(rows) > MAX_ROWS:
            raise ValueError(f"查询结果超过 {MAX_ROWS} 行，请缩小查询范围")

        return {
            "columns": columns,
            "rows": rows,
            "count": len(rows)
        }

    finally:
        conn.close()
