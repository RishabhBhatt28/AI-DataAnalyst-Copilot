import pandas as pd

def get_missing_summary(df):
    """Returns a dataframe summarizing missing values in each column."""
    missing = df.isnull().sum()
    if missing.sum() == 0:
        return pd.DataFrame() # Return empty if no missing data
        
    missing_percent = (missing / len(df)) * 100
    summary = pd.DataFrame({
        'Missing Values': missing,
        'Percentage (%)': missing_percent
    })
    return summary[summary['Missing Values'] > 0]

def clean_data(df):
    """
    Cleans the dataframe by:
    1. Dropping duplicate rows.
    2. Filling missing numeric values with the median.
    3. Filling missing categorical values with the mode.
    """
    # Remove duplicates
    initial_shape = df.shape
    df = df.drop_duplicates().copy()
    duplicates_removed = initial_shape[0] - df.shape[0]
    
    # Handle missing values
    numeric_cols = df.select_dtypes(include=['number']).columns
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    # Fill numeric with median
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df[col].median())
            
    # Fill categorical with mode
    for col in categorical_cols:
        if df[col].isnull().sum() > 0:
            mode_val = df[col].mode()
            if not mode_val.empty:
                df[col] = df[col].fillna(mode_val[0])
            else:
                df[col] = df[col].fillna("Unknown")
                
    return df, duplicates_removed
