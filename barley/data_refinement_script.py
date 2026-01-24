"""
USDA Barley Dataset Refinement Script
Author: Muhammad Usman, Scientific Officer

This script processes the raw BARLEY.xlsx file and creates a clean, 
Kaggle-ready CSV file containing annual (Marketing Year) data only.

Source: USDA Economic Research Service (ERS)
        https://www.ers.usda.gov/data-products/commodity-costs-and-returns
"""

import pandas as pd
import numpy as np
from pathlib import Path

def refine_barley_data(input_file='BARLEY.xlsx', output_file='barley_refined.csv'):
    """
    Refine the USDA Barley dataset by extracting annual data only.
    
    Parameters:
    -----------
    input_file : str
        Path to the input Excel file
    output_file : str
        Path to the output CSV file
    
    Returns:
    --------
    pd.DataFrame
        The refined dataset
    """
    
    print("=" * 70)
    print("USDA Barley Dataset Refinement")
    print("=" * 70)
    
    # Read the Excel file without headers
    print(f"\n1. Reading data from {input_file}...")
    df_raw = pd.read_excel(input_file, header=None)
    print(f"   Raw data shape: {df_raw.shape}")
    
    # Extract column names from row 1 (index 1)
    print("\n2. Extracting column headers...")
    columns = df_raw.iloc[1].tolist()
    
    # Clean column names
    column_mapping = {
        0: 'Marketing_Year',
        1: 'Period',
        2: 'Beginning_Stocks',
        3: 'Production',
        4: 'Imports',
        5: 'Total_Supply',
        6: 'Food_Alcohol_Industrial',
        7: 'Seed_Use',
        8: 'Feed_Residual',
        9: 'Total_Domestic_Use',
        10: 'Exports',
        11: 'Total_Use',
        12: 'Ending_Stocks'
    }
    
    # Start from row 2 (skip title and header rows)
    df = df_raw.iloc[2:].copy()
    df.columns = range(len(df.columns))
    df = df.rename(columns=column_mapping)
    
    print(f"   Columns mapped: {list(column_mapping.values())}")
    
    # Filter for annual data only (MY June-May rows)
    print("\n3. Filtering for annual data only (MY June-May)...")
    df_annual = df[df['Period'].astype(str).str.contains('MY June-May', na=False)].copy()
    print(f"   Annual records found: {len(df_annual)}")
    
    # Forward fill Marketing_Year values
    print("\n4. Processing Marketing Year values...")
    # Get all marketing years from rows where Period is not NaN and doesn't contain 'Q'
    marketing_years = df[df['Period'].notna() & ~df['Period'].astype(str).str.contains('Q', na=False)]['Marketing_Year']
    
    # For annual data, extract marketing year from the row above
    df_annual_indexed = df_annual.copy()
    df_annual_indexed['Marketing_Year'] = None
    
    for idx in df_annual.index:
        # Look backwards to find the marketing year
        for i in range(idx, -1, -1):
            year_val = df.loc[i, 'Marketing_Year']
            if pd.notna(year_val) and str(year_val) != 'nan':
                # Check if it looks like a year (contains /)
                if '/' in str(year_val):
                    df_annual_indexed.loc[idx, 'Marketing_Year'] = year_val
                    break
    
    df_annual = df_annual_indexed
    
    # Remove the Period column as it's redundant (all are "MY June-May")
    df_annual = df_annual.drop('Period', axis=1)
    
    print(f"   Marketing years extracted: {df_annual['Marketing_Year'].nunique()} unique years")
    
    # Convert numeric columns to float
    print("\n5. Converting numeric columns to proper data types...")
    numeric_columns = [col for col in df_annual.columns if col != 'Marketing_Year']
    
    for col in numeric_columns:
        df_annual[col] = pd.to_numeric(df_annual[col], errors='coerce')
    
    # Remove rows where all numeric values are NaN
    df_annual = df_annual.dropna(subset=numeric_columns, how='all')
    
    # Reset index
    df_annual = df_annual.reset_index(drop=True)
    
    print(f"   Final dataset shape: {df_annual.shape}")
    
    # Data quality checks
    print("\n6. Data Quality Assessment:")
    print(f"   - Total records: {len(df_annual)}")
    print(f"   - Date range: {df_annual['Marketing_Year'].iloc[0]} to {df_annual['Marketing_Year'].iloc[-1]}")
    print(f"   - Missing values per column:")
    for col in df_annual.columns:
        missing = df_annual[col].isna().sum()
        if missing > 0:
            print(f"     * {col}: {missing} ({missing/len(df_annual)*100:.1f}%)")
    
    # Calculate summary statistics
    print("\n7. Summary Statistics:")
    print(df_annual[numeric_columns].describe().round(2))
    
    # Save to CSV
    print(f"\n8. Saving refined data to {output_file}...")
    df_annual.to_csv(output_file, index=False)
    print(f"   [OK] File saved successfully!")
    
    # Display first few rows
    print("\n9. Preview of refined data:")
    print(df_annual.head(10).to_string())
    
    print("\n" + "=" * 70)
    print("Data refinement completed successfully!")
    print("=" * 70)
    
    return df_annual

if __name__ == "__main__":
    # Run the refinement
    df_refined = refine_barley_data()
    
    print("\n[OK] Dataset is ready for Kaggle upload!")
    print(f"[OK] Total annual records: {len(df_refined)}")
    print(f"[OK] Columns: {len(df_refined.columns)}")
