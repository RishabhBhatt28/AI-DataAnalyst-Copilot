import streamlit as st
import pandas as pd
import io

from utils.data_cleaning import get_missing_summary, clean_data
from utils.visualization import generate_bar_chart, generate_histogram, generate_line_chart, generate_correlation_heatmap
from utils.insights import generate_insights, format_report

# Setup Streamlit page configuration
st.set_page_config(page_title="AI Data Analyst Copilot", page_icon="📊", layout="wide")

st.title("📊 AI Data Analyst Copilot")
st.markdown("Upload a dataset (CSV or Excel) and let the AI instantly analyze it, clean it, and extract insights! Completely open source and free. 🚀")

# 1. Dataset Upload
uploaded_file = st.file_uploader("Upload your dataset", type=['csv', 'xlsx'])

if uploaded_file is not None:
    try:
        # Load data based on file type
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.success("Dataset successfully loaded!")
        
        # 2. Data Overview
        st.header("1. Data Overview")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Dataset Shape")
            st.write(f"**Rows:** {df.shape[0]}")
            st.write(f"**Columns:** {df.shape[1]}")
            st.subheader("Data Types")
            st.dataframe(df.dtypes.astype(str), use_container_width=True)
            
        with col2:
            st.subheader("First 10 Rows")
            st.dataframe(df.head(10), use_container_width=True)
            
        st.subheader("Basic Statistics")
        st.dataframe(df.describe(), use_container_width=True)
        
        # 3. Data Cleaning
        st.header("2. Data Cleaning & Preprocessing")
        st.write("Automatically detecting missing values and duplicates...")
        
        missing_summary = get_missing_summary(df)
        if not missing_summary.empty:
            st.write("**Missing Values Detected:**")
            st.dataframe(missing_summary, use_container_width=True)
            missing_str = missing_summary.to_string()
        else:
            st.write("✔ No missing values detected.")
            missing_str = "None"
            
        # Clean the data
        with st.spinner("Cleaning data (removing duplicates & filling missing values)..."):
            clean_df, duplicates_removed = clean_data(df)
            st.success(f"Data cleaned! Removed {duplicates_removed} duplicate rows.")
            
        # 4. Automated Visualizations
        st.header("3. Data Visualizations")
        
        numeric_cols = clean_df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = clean_df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        tab1, tab2, tab3 = st.tabs(["Distributions", "Relationships", "Time Series"])
        
        with tab1:
            st.subheader("Categorical Features")
            if categorical_cols:
                selected_cat = st.selectbox("Select variable:", categorical_cols)
                st.plotly_chart(generate_bar_chart(clean_df, selected_cat), use_container_width=True)
            else:
                st.write("No categorical variables found.")
                
            st.subheader("Numerical Features")
            if numeric_cols:
                selected_num = st.selectbox("Select variable:", numeric_cols)
                st.plotly_chart(generate_histogram(clean_df, selected_num), use_container_width=True)
            else:
                st.write("No numerical variables found.")
                
        with tab2:
            st.subheader("Correlation Heatmap")
            heatmap = generate_correlation_heatmap(clean_df)
            if heatmap:
                st.plotly_chart(heatmap, use_container_width=True)
            else:
                st.write("Not enough numerical columns to compute correlations.")
                
        with tab3:
            st.subheader("Time Series (Trend)")
            time_cols = [col for col in categorical_cols if 'date' in col.lower() or 'time' in col.lower() or 'year' in col.lower()]
            # Pandas datetime columns
            datetime_cols = clean_df.select_dtypes(include=['datetime']).columns.tolist()
            potential_time_cols = list(set(time_cols + datetime_cols))
            
            if potential_time_cols and numeric_cols:
                date_col = st.selectbox("Select Time/Date column:", potential_time_cols)
                y_col = st.selectbox("Select Numeric Value:", numeric_cols, key='time_y')
                st.plotly_chart(generate_line_chart(clean_df, date_col, y_col), use_container_width=True)
            else:
                st.info("No distinct time/date columns identified for time series plotting. Make sure column names contain 'date' or 'time'.")
                
        # 5. Insight & Report Generator
        st.header("4. Automated Insights")
        with st.spinner("Generating Insights..."):
            insights = generate_insights(clean_df)
            for insight in insights:
                st.info(f"💡 {insight}")
                
        # 6. Download Report
        st.header("5. Download Report")
        report_text = format_report(clean_df, insights, duplicates_removed, missing_str)
        
        st.download_button(
            label="📄 Download Analyst Report (TXT)",
            data=report_text,
            file_name="AI_Copilot_Report.txt",
            mime="text/plain"
        )
        
    except Exception as e:
        st.error(f"An error occurred while processing the file: {e}")
