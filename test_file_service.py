
import pandas as pd
from services.file_service import read_uploaded_file


# 创建一个模拟 CSV 文件
data = {
    "日期": ["2026-01-01", "2026-01-02", "2026-01-03"],
    "区域": ["华南", "华东", "华北"],
    "产品": ["手机", "电脑", "平板"],
    "销售额": [12000, 18000, 9000]
}

df = pd.DataFrame(data)

# 保存测试文件
df.to_csv(
    "test_sales.csv",
    index=False,
    encoding="utf-8-sig"
)

# 模拟 Streamlit 上传文件对象
with open("test_sales.csv", "rb") as f:

    class UploadedFile:
        name = "test_sales.csv"

        def __init__(self, file):
            self.file = file

        def read(self, *args):
            return self.file.read(*args)

        def seek(self, *args):
            return self.file.seek(*args)

    uploaded_file = UploadedFile(f)

    result = read_uploaded_file(uploaded_file)

    print("读取成功！")
    print("\n字段名称：")
    print(result.columns.tolist())

    print("\n数据内容：")
    print(result)
