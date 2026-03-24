import pandas as pd
import numpy as np

def generate_insights(df):
    """Analyzes the dataframe and returns a list of insights."""
    insights = []
    
    numeric_cols = df.select_dtypes(include=['number']).columns
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    # Insights for categorical columns
    for col in categorical_cols:
        if df[col].nunique() < len(df) and df[col].nunique() > 0:
            mode_val = df[col].mode()[0]
            mode_count = (df[col] == mode_val).sum()
            insights.append(f"In column '{col}', the most frequent category is '{mode_val}' (appears {mode_count} times).")
            break # Just one categorical insight to avoid clutter
            
    # Insights for numeric columns
    for col in numeric_cols:
        max_val = df[col].max()
        min_val = df[col].min()
        insights.append(f"For '{col}', the highest value is {max_val:.2f} and the lowest is {min_val:.2f}.")
        break # Just one numeric insight
        
    # Correlation insights
    if len(numeric_cols) >= 2:
        corr_matrix = df[numeric_cols].corr().abs()
        # Find max correlation avoiding the diagonal
        upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
        
        # find variables with high correlation
        high_corr_pairs = []
        for col in upper.columns:
            for row in upper.index:
                if pd.notna(upper.loc[row, col]) and upper.loc[row, col] > 0.75:
                    high_corr_pairs.append((row, col, upper.loc[row, col]))
        
        if high_corr_pairs:
            pair = high_corr_pairs[0]
            insights.append(f"High correlation (>{pair[2]:.2f}) detected between '{pair[0]}' and '{pair[1]}', indicating a strong relationship.")
            
    if not insights:
        insights.append("The dataset is too small or uniform to generate meaningful automated insights.")
        
    return insights

def format_report(df, insights, duplicates_removed, missing_summary_str):
    """Formats the extracted information into a text report."""
    report = "=== AI DATA ANALYST COPILOT - AUTOMATED REPORT ===\n\n"
    
    report += "1. DATASET OVERVIEW\n"
    report += "-"*20 + "\n"
    report += f"Total Rows: {df.shape[0]}\n"
    report += f"Total Columns: {df.shape[1]}\n"
    report += f"Column Names: {', '.join(df.columns.tolist())}\n\n"
    
    report += "2. DATA CLEANING SUMMARY\n"
    report += "-"*20 + "\n"
    report += f"Duplicate Rows Removed: {duplicates_removed}\n"
    report += f"Missing Values Handled:\n{missing_summary_str}\n\n"
    
    report += "3. KEY INSIGHTS\n"
    report += "-"*20 + "\n"
    for i, insight in enumerate(insights, 1):
        report += f"{i}. {insight}\n"
        
    report += "\n=== END OF REPORT ===\n"
    report += "Generated automatically by AI Data Analyst Copilot."
    return report
