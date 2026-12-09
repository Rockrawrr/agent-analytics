
import streamlit as st
import pandas as pd

from services.ollama_service import generate_sql
from services.sql_service import execute_sql
from services.file_service import (
    read_uploaded_file,
    get_excel_sheets
)
from services.analysis_service import explain_data
from services.data_service import import_dataframe


# ==================================
# 页面配置
# ==================================

st.set_page_config(
    page_title="AI 数据分析助手",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI 数据分析助手")

st.markdown("""
欢迎使用 AI 数据分析助手。

你可以上传 CSV 或 Excel 文件，
通过自然语言提问，让 AI 帮你分析业务数据。
""")

st.divider()


# ==================================
# 一、文件上传
# ==================================

st.subheader("📁 导入业务数据")

uploaded_file = st.file_uploader(
    "上传 CSV 或 Excel 文件",
    type=["csv", "xlsx", "xls"],
    help="支持 CSV、XLSX 和 XLS 格式"
)

if uploaded_file is not None:

    try:
        # 获取 Excel 工作表
        sheet_name = 0

        if uploaded_file.name.lower().endswith((".xlsx", ".xls")):

            sheets = get_excel_sheets(uploaded_file)

            if not sheets:
                st.error("Excel 文件中没有可用的工作表。")
                st.stop()

            sheet_name = st.selectbox(
                "请选择 Excel 工作表",
                options=sheets
            )

        # 读取文件
        df = read_uploaded_file(
            uploaded_file,
            sheet_name
        )

        # 保存文件数据
        st.session_state["uploaded_df"] = df
        st.session_state["uploaded_filename"] = uploaded_file.name

        # 文件预览
        st.success(f"文件读取成功：{uploaded_file.name}")

        st.caption(
            f"共 {len(df)} 行，{len(df.columns)} 列"
        )

        st.dataframe(
            df.head(20),
            use_container_width=True,
            hide_index=True
        )

    except Exception as e:
        st.error(f"文件读取失败：{e}")


# ==================================
# 二、导入 SQLite 数据库
# ==================================

if "uploaded_df" in st.session_state:

    if st.button(
        "导入数据库并用于 AI 分析",
        type="primary"
    ):

        try:
            result = import_dataframe(
                st.session_state["uploaded_df"]
            )

            st.session_state["active_table"] = result["table_name"]
            st.session_state["active_columns"] = result["columns"]
            st.session_state["data_imported"] = True

            # 清除旧查询和报告
            st.session_state.pop("generated_sql", None)
            st.session_state.pop("query_result", None)
            st.session_state.pop("analysis_report", None)

            st.success(
                f"导入成功！共导入 {result['row_count']} 条记录。"
            )

        except Exception as e:
            st.error(f"数据导入失败：{e}")


# 显示当前数据来源
if st.session_state.get("data_imported"):

    st.info(
        f"当前分析数据：{st.session_state['uploaded_filename']}"
    )

elif "uploaded_df" not in st.session_state:

    st.info("尚未导入文件，将使用默认销售示例数据库。")


st.divider()


# ==================================
# 三、输入自然语言问题
# ==================================

st.subheader("💬 数据分析")

question = st.text_input(
    "请输入你的数据分析问题",
    placeholder="例如：各区域销售额分别是多少？"
)


# ==================================
# 四、AI 生成 SQL
# ==================================

if st.button("开始分析", type="primary"):

    if not question.strip():

        st.warning("请先输入分析问题。")

    else:

        try:

            with st.spinner("AI 正在生成 SQL..."):

                # 判断使用哪张数据表
                if st.session_state.get("data_imported"):

                    table_name = st.session_state["active_table"]
                    columns = st.session_state["active_columns"]

                    sql = generate_sql(
                        question,
                        table_name=table_name,
                        columns=columns
                    )

                else:

                    # 默认使用原始 sales 表
                    sql = generate_sql(question)

            st.session_state["generated_sql"] = sql
            st.session_state["analysis_question"] = question

            # 新问题生成后，清除旧查询结果和报告
            st.session_state.pop("query_result", None)
            st.session_state.pop("query_question", None)
            st.session_state.pop("analysis_report", None)

        except Exception as e:

            st.error(f"SQL 生成失败：{e}")


# ==================================
# 五、展示和执行 SQL
# ==================================

if "generated_sql" in st.session_state:

    st.subheader("一、AI 生成的 SQL")

    edited_sql = st.text_area(
        "你可以检查或修改 SQL：",
        value=st.session_state["generated_sql"],
        height=160
    )

    if st.button("确认并执行 SQL", type="primary"):

        try:

            with st.spinner("正在查询数据库..."):

                result = execute_sql(edited_sql)

                query_df = pd.DataFrame(
                    result["rows"],
                    columns=result["columns"]
                )

                st.session_state["query_result"] = query_df

                st.session_state["query_question"] = (
                    st.session_state["analysis_question"]
                )

                # 新查询执行成功后，清除旧报告
                st.session_state.pop("analysis_report", None)

            st.success("查询成功！")

        except Exception as e:

            st.error(f"查询失败：{e}")


# ==================================
# 六、展示查询结果
# ==================================

if "query_result" in st.session_state:

    st.divider()

    st.subheader("二、数据查询结果")

    st.caption(
        f"分析问题：{st.session_state['query_question']}"
    )

    df = st.session_state["query_result"]

    st.metric("查询记录数", len(df))

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # ==================================
    # 七、AI 数据分析解读
    # ==================================

    st.subheader("三、AI 数据分析解读")

    if st.button("生成 AI 分析报告"):

        try:

            with st.spinner("AI 正在分析查询结果..."):

                explanation = explain_data(
                    question=st.session_state["query_question"],
                    columns=df.columns.tolist(),
                    rows=df.values.tolist()
                )

            st.session_state["analysis_report"] = explanation

        except Exception as e:

            st.error(f"AI 分析失败：{e}")

    if "analysis_report" in st.session_state:

        st.markdown(
            st.session_state["analysis_report"]
        )

    # ==================================
    # 八、自动生成图表
    # ==================================

    st.subheader("四、数据可视化")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    category_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    if numeric_columns and category_columns:

        x_column = category_columns[0]
        y_column = numeric_columns[0]

        # 日期字段使用折线图
        if (
            "date" in x_column.lower()
            or "日期" in x_column
        ):

            st.line_chart(
                df,
                x=x_column,
                y=y_column
            )

        # 其他分类字段使用柱状图
        else:

            st.bar_chart(
                df,
                x=x_column,
                y=y_column
            )

    else:

        st.info("当前查询结果暂不适合自动生成图表。")
