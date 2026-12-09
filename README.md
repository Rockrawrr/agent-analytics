# AI 数据分析助手 (Agent Analytics)

一个基于 **Streamlit + Ollama (qwen3:4b) + SQLite** 的本地 AI 数据分析工具。

上传 CSV / Excel 业务数据，用自然语言提问，AI 自动生成 SQL 查询、展示结果、生成分析报告，并自动绘制图表。全部模型调用走本地 Ollama，数据不出本机。

## 功能

- **数据导入**：支持 CSV、XLSX、XLS；Excel 文件可选择工作表
- **自然语言查询**：把中文问题翻译成 SQLite 查询语句
- **SQL 可编辑**：生成后可在界面上检查、手动修改再执行
- **结果展示**：查询结果以表格 + 记录数指标呈现
- **AI 分析解读**：根据真实查询结果生成中文分析报告（不编造数据）
- **自动图表**：日期字段画折线图，其他分类字段画柱状图
- **安全只读**：SQLite 以只读模式打开，并通过 `set_authorizer` 只放行 SELECT / READ / FUNCTION，禁止写操作；单次查询最多返回 100 行

## 环境要求

- Python 3.10+
- [Ollama](https://ollama.com/) 本地服务，并已拉取模型：

```bash
ollama pull qwen3:4b
```

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 初始化示例数据库（生成 database/demo.db 与 200 条模拟销售数据）
python init_db.py

# 3. 启动应用
streamlit run app.py
```

浏览器打开后即可使用。

## 使用流程

1. **导入业务数据**（可选）：上传 CSV / Excel，选择工作表并预览
2. **导入数据库**：点击「导入数据库并用于 AI 分析」，数据写入 `uploaded_data` 表；不导入则使用默认的 `sales` 示例表
3. **输入问题**：例如「各区域销售额分别是多少？」
4. **开始分析**：AI 生成 SQL
5. **确认并执行 SQL**：检查 / 修改后执行
6. **生成 AI 分析报告**：得到中文解读
7. **查看图表**：自动按字段类型选择折线图或柱状图

## 项目结构

```
agent-analytics/
├── app.py                      # Streamlit 主界面
├── init_db.py                  # 生成示例销售数据库
├── requirements.txt
├── database/
│   └── demo.db                 # SQLite 示例库（由 init_db.py 生成）
├── services/
│   ├── file_service.py         # 读取上传的 CSV / Excel
│   ├── data_service.py         # DataFrame 导入 SQLite
│   ├── ollama_service.py       # 自然语言 → SQL
│   ├── sql_service.py          # 只读安全执行 SQL
│   └── analysis_service.py     # 查询结果 → 中文分析报告
└── test_*.py                   # 各模块的手工验证脚本
```

## 说明

- 模型与 Ollama 地址写在 `services/ollama_service.py`、`services/analysis_service.py` 顶部（`OLLAMA_URL`、`MODEL_NAME`），可按需修改。
- 上传的数据会覆盖 `uploaded_data` 表（`if_exists="replace"`），每次导入以最新文件为准。
- `database/demo.db` 为示例数据，可随时用 `python init_db.py` 重新生成。
