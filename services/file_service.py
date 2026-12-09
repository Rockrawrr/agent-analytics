
import pandas as pd
from io import BytesIO


def read_uploaded_file(uploaded_file, sheet_name=0):

    uploaded_file.seek(0)
    """
    读取 Streamlit 上传的 CSV 或 Excel 文件。

    参数：
        uploaded_file: Streamlit 上传的文件对象
        sheet_name: Excel 工作表名称或索引

    返回：
        pandas.DataFrame
    """

    filename = uploaded_file.name.lower()

    try:
        # 读取 CSV
        if filename.endswith(".csv"):
            df = pd.read_csv(
                uploaded_file,
                encoding="utf-8-sig"
            )

        # 读取 Excel
        elif filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(
                uploaded_file,
                sheet_name=sheet_name
            )

        else:
            raise ValueError("不支持的文件格式，请上传 CSV 或 Excel 文件。")

        # 检查是否为空
        if df.empty:
            raise ValueError("文件中没有可读取的数据。")

        # 检查字段名称
        if df.columns.isnull().any():
            raise ValueError("文件中存在空字段名称，请检查表头。")

        # 去除字段名称前后空格
        df.columns = df.columns.astype(str).str.strip()

        return df

    except UnicodeDecodeError:
        uploaded_file.seek(0)

        try:
            df = pd.read_csv(
                uploaded_file,
                encoding="gbk"
            )
            return df
        except Exception as e:
            raise ValueError(f"CSV 编码读取失败：{e}")

    except Exception as e:
        raise ValueError(f"文件读取失败：{e}")


def get_excel_sheets(uploaded_file):
    """
    获取 Excel 文件中的所有工作表名称。
    """

    try:
        uploaded_file.seek(0)
        excel_file = pd.ExcelFile(uploaded_file)
        return excel_file.sheet_names

    except Exception as e:
        raise ValueError(f"读取 Excel 工作表失败：{e}")
