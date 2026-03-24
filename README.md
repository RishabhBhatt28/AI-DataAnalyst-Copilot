# AI Data Analyst Copilot

A beginner-friendly data analysis and insight generator web application built with Streamlit and Python.

## Features
- Upload CSV or Excel datasets
- Automatic data cleaning (handling missing values, duplicates)
- Automated Exploratory Data Analysis (EDA) visualizations using Plotly
- Automatic insight generation
- Downloadable text report

## Project Structure
- `app.py`: Main Streamlit application
- `utils/data_cleaning.py`: Functions for missing value detection and duplicate removal
- `utils/visualization.py`: Automated Plotly charts
- `utils/insights.py`: Insight extraction and report generation

## How to Run

1. Open your terminal in this directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
