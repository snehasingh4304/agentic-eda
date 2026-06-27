import os
import pandas as pd
import streamlit as st

from agents.schema_agent import SchemaAgent
from agents.quality_agent import QualityAgent
from agents.statistics_agent import StatisticsAgent
from agents.visualization_agent import VisualizationAgent
from agents.chat_agent import ChatAgent
from services.llm_service import LLMService
from agents.plotly_visualization_agent import PlotlyVisualizationAgent
from agents.automl_agent import AutoMLAgent

# ======================================================
# PAGE CONFIG
# ======================================================

st.set_page_config(
    page_title="Agentic AI EDA",
    page_icon="🤖",
    layout="wide"
)

# ======================================================
# SESSION STATE
# ======================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "dataset_context" not in st.session_state:
    st.session_state.dataset_context = ""

# ======================================================
# TITLE
# ======================================================

st.title("🤖 Agentic AI EDA Pipeline")
st.caption("Analyze any CSV dataset using multiple AI agents powered by Ollama.")

# ======================================================
# SIDEBAR
# ======================================================

with st.sidebar:

    st.header("📁 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    st.divider()

    st.header("ℹ️ About")

    st.write("""
This application performs:

- 📊 Exploratory Data Analysis
- 📋 Schema Detection
- ✅ Data Quality Analysis
- 📈 Statistical Summary
- 📊 Visualizations
- 🤖 AI Insights
- 💬 Chat with Dataset
- 🤖 AutoML
""")

# ======================================================
# LOAD DATASET
# ======================================================

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("✅ Dataset loaded successfully!")

    # ==================================================
    # RUN AGENTS
    # ==================================================

    schema_agent = SchemaAgent(df)
    schema = schema_agent.analyze_schema()

    quality_agent = QualityAgent(df)
    quality = quality_agent.analyze_quality()

    statistics_agent = StatisticsAgent(df)
    statistics = statistics_agent.generate_statistics()

    visualization_agent = VisualizationAgent(df)
    visualization_agent.generate_visualizations()

    # ==================================================
    # DATASET CONTEXT (Used for AI Chat)
    # ==================================================

    dataset_context = f"""
Dataset Summary

Rows:
{df.shape[0]}

Columns:
{df.shape[1]}

Column Names:
{list(df.columns)}

Numeric Columns:
{schema["numeric_columns"]}

Categorical Columns:
{schema["categorical_columns"]}

Missing Values:
{quality["missing_values"]}

Outliers:
{quality["outliers"]}

Quality Score:
{quality["quality_score"]}%
"""

    st.session_state.dataset_context = dataset_context

    # ==================================================
    # TABS
    # ==================================================

    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "📊 Summary",
        "📋 Schema",
        "✅ Quality",
        "📈 Statistics",
        "📊 Visualizations",
        "🤖 AI Insights",
        "💬 Chat",
        "🤖 AutoML"
    ])
        # ==================================================
    # TAB 1 : SUMMARY
    # ==================================================

    with tab1:

        st.header("📊 Dataset Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Rows", df.shape[0])

        with col2:
            st.metric("Columns", df.shape[1])

        with col3:
            memory = round(df.memory_usage(deep=True).sum() / 1024, 2)
            st.metric("Memory (KB)", memory)

        st.divider()

        st.subheader("📄 Dataset Preview")

        st.dataframe(
            df.head(20),
            use_container_width=True
        )

    # ==================================================
    # TAB 2 : SCHEMA
    # ==================================================

    with tab2:

        st.header("📋 Schema Analysis")

        left, right = st.columns(2)

        with left:

            st.subheader("Column Names")
            st.write(schema["column_names"])

            st.subheader("Numeric Columns")
            st.success(schema["numeric_columns"])

            st.subheader("Categorical Columns")
            st.info(schema["categorical_columns"])

        with right:

            st.subheader("Data Types")
            st.json(schema["data_types"])

            st.subheader("Missing Values")
            st.json(schema["missing_values"])

    # ==================================================
    # TAB 3 : DATA QUALITY
    # ==================================================

    with tab3:

        st.header("✅ Data Quality Report")

        score = quality["quality_score"]

        st.metric(
            "Quality Score",
            f"{score}%"
        )

        st.progress(score / 100)

        left, right = st.columns(2)

        with left:

            st.subheader("Duplicate Rows")

            st.metric(
                "Duplicates",
                quality["duplicate_rows"]
            )

            st.subheader("Missing Values")

            st.json(
                quality["missing_values"]
            )

        with right:

            st.subheader("Outlier Report")

            st.json(
                quality["outliers"]
            )

    # ==================================================
    # TAB 4 : STATISTICS
    # ==================================================

    with tab4:

        st.header("📈 Statistical Summary")

        st.write(
            "Click on a feature to view detailed statistics."
        )

        for column, values in statistics["statistics"].items():

            with st.expander(f"📌 {column}"):

                c1, c2 = st.columns(2)

                with c1:

                    st.metric(
                        "Mean",
                        round(values["mean"], 3)
                    )

                    st.metric(
                        "Median",
                        round(values["median"], 3)
                    )

                    st.metric(
                        "Mode",
                        round(values["mode"], 3)
                    )

                    st.metric(
                        "Minimum",
                        round(values["minimum"], 3)
                    )

                    st.metric(
                        "Maximum",
                        round(values["maximum"], 3)
                    )

                with c2:

                    st.metric(
                        "Variance",
                        round(values["variance"], 3)
                    )

                    st.metric(
                        "Std Deviation",
                        round(values["std_dev"], 3)
                    )

                    st.metric(
                        "Skewness",
                        round(values["skewness"], 3)
                    )

                    st.metric(
                        "Kurtosis",
                        round(values["kurtosis"], 3)
                    )

                    st.write("Quartiles")

                    st.json(values["quartiles"])
        # ==================================================
    # TAB 5 : VISUALIZATIONS
    # ==================================================

    with tab5:

        st.header("📊 Interactive Visualizations")

        plotly_agent = PlotlyVisualizationAgent(df)

        numeric_columns = schema["numeric_columns"]

        chart_type = st.selectbox(
            "Select Chart Type",
            [
                "Histogram",
                "Box Plot",
                "Scatter Plot",
                "Correlation Heatmap"
            ]
        )

        if chart_type == "Histogram":

            column = st.selectbox(
                "Select Column",
                numeric_columns,
                key="hist"
            )

            fig = plotly_agent.histogram(column)

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Box Plot":

            column = st.selectbox(
                "Select Column",
                numeric_columns,
                key="box"
            )

            fig = plotly_agent.boxplot(column)

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Scatter Plot":

            col1, col2 = st.columns(2)

            with col1:
                x = st.selectbox(
                    "X Axis",
                    numeric_columns,
                    key="x"
                )

            with col2:
                y = st.selectbox(
                    "Y Axis",
                    numeric_columns,
                    key="y"
                )

            fig = plotly_agent.scatter(x, y)

            st.plotly_chart(fig, use_container_width=True)

        else:

            fig = plotly_agent.correlation_heatmap()

            st.plotly_chart(fig, use_container_width=True)
    # ==================================================
    # TAB 6 : AI INSIGHTS
    # ==================================================

    with tab6:

        st.header("🤖 AI Insights")

        if st.button("Generate AI Insights", use_container_width=True):

            with st.spinner("AI is analyzing your dataset..."):

                llm = LLMService()

                prompt = f"""
You are an expert Data Scientist.

Dataset Information

Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Names:
{list(df.columns)}

Missing Values:
{quality["missing_values"]}

Outliers:
{quality["outliers"]}

Quality Score:
{quality["quality_score"]}%

Provide:

1. Executive Summary
2. Data Quality Assessment
3. Interesting Patterns
4. Machine Learning Recommendation
5. Final Conclusion

Limit your answer to around 250 words.
"""

                answer = llm.generate_insights(prompt)

                st.markdown(answer)

    # ==================================================
    # TAB 7 : CHAT WITH DATASET
    # ==================================================

    with tab7:

        st.header("💬 Chat with Dataset")

        st.subheader("💡 Suggested Questions")

        suggestions = [
            "Summarize this dataset.",
            "What are the data quality issues?",
            "Which columns contain outliers?",
            "Which features are highly correlated?",
            "Recommend the best machine learning model.",
            "Give me an overview of this dataset."
        ]

        cols = st.columns(2)

        for index, suggestion in enumerate(suggestions):

            if cols[index % 2].button(
                suggestion,
                key=f"suggestion_{index}",
                use_container_width=True
            ):
                st.session_state.messages.append({
                    "role": "user",
                    "content": suggestion
                })

        st.divider()

        col1, col2 = st.columns([5, 1])

        with col2:

            if st.button("🗑 Clear"):

                st.session_state.messages = []
                st.rerun()

        # Show previous conversation

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        question = st.chat_input(
            "Ask anything about your dataset..."
        )

        if question:

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

        if (
            st.session_state.messages
            and st.session_state.messages[-1]["role"] == "user"
        ):

            latest_question = st.session_state.messages[-1]["content"]

            with st.chat_message("assistant"):

                with st.spinner("Thinking..."):

                    chat = ChatAgent()

                    answer = chat.ask(
                        st.session_state.dataset_context,
                        latest_question
                    )

                    st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

    # ==================================================
    # DOWNLOAD SECTION
    # ==================================================

    st.divider()

    st.header("📥 Downloads")

    col1, col2 = st.columns(2)

    with col1:

        if os.path.exists("reports/report.html"):

            with open("reports/report.html", "rb") as file:

                st.download_button(
                    "📄 Download HTML Report",
                    file,
                    file_name="EDA_Report.html",
                    mime="text/html",
                    use_container_width=True
                )

    with col2:

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📊 Download Dataset",
            csv,
            file_name="dataset.csv",
            mime="text/csv",
            use_container_width=True
        )
    with tab8:

        st.header("🤖 AutoML")

        st.write("Train multiple Machine Learning models automatically.")

        # Select target column
        target = st.selectbox(
            "🎯 Select Target Column",
            df.columns
        )

        st.divider()

        if st.button("🚀 Train Models", use_container_width=True):

            with st.spinner("Training multiple models..."):

                automl = AutoMLAgent(df, target)

                result = automl.run()

            st.success("✅ Training Completed!")

            # ---------------------------------
            # Problem Type
            # ---------------------------------

            st.subheader("📌 Problem Type")

            st.info(result["problem"])

            # ---------------------------------
            # Model Comparison
            # ---------------------------------

            st.subheader("📊 Model Performance")

            result_df = pd.DataFrame({

                "Model": result["results"].keys(),

                "Score": result["results"].values()

            })

            st.dataframe(
                result_df,
                use_container_width=True
            )

            # ---------------------------------
            # Best Model
            # ---------------------------------

            st.subheader("🏆 Best Model")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Model",
                    result["best_model"]
                )

            with col2:

                st.metric(
                    "Score",
                    result["best_score"]
                )

            # ---------------------------------
            # Download Model
            # ---------------------------------

            model_path = "models/trained_models/best_model.pkl"

            if os.path.exists(model_path):

                with open(model_path, "rb") as file:

                    st.download_button(

                        label="📥 Download Best Model",

                        data=file,

                        file_name="best_model.pkl",

                        mime="application/octet-stream",

                        use_container_width=True
                    )
    if os.path.exists("reports/EDA_Report.pdf"):

        with open("reports/EDA_Report.pdf", "rb") as file:

            st.download_button(
                "📄 Download PDF Report",
                file,
                file_name="EDA_Report.pdf",
                mime="application/pdf"
            )