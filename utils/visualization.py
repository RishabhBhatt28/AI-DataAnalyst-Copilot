import plotly.express as px
import pandas as pd

def generate_bar_chart(df, column):
    """Generates a bar chart for categorical columns."""
    val_counts = df[column].value_counts().reset_index()
    val_counts.columns = [column, 'Count']
    # If there are too many categories, limit to top 20 for readability
    if len(val_counts) > 20:
        val_counts = val_counts.head(20)
    fig = px.bar(val_counts, x=column, y='Count', title=f'Distribution of {column}', color=column)
    return fig

def generate_histogram(df, column):
    """Generates a histogram for numerical columns."""
    fig = px.histogram(df, x=column, title=f'Histogram of {column}', marginal='box', nbins=30)
    return fig

def generate_line_chart(df, date_col, numeric_col):
    """Generates a line chart for time series data."""
    # Group by date and calculate mean
    df_sorted = df.sort_values(by=date_col)
    fig = px.line(df_sorted, x=date_col, y=numeric_col, title=f'Trend of {numeric_col} over time')
    return fig

def generate_correlation_heatmap(df):
    """Generates a correlation heatmap for numerical columns."""
    numerical_df = df.select_dtypes(include=['number'])
    if numerical_df.shape[1] < 2:
        return None
        
    corr_matrix = numerical_df.corr()
    fig = px.imshow(corr_matrix, text_auto=True, color_continuous_scale='RdBu_r', 
                    title='Correlation Heatmap', aspect='auto')
    return fig
