import pandas as pd
import numpy as np
import os

def refine_sorghum_data(input_file, output_dir):
    print(f"Loading data from {input_file}...")
    
    # Load the Excel file, skipping the title row and footer
    # Based on exploration, the data starts around row 6 (header)
    df = pd.read_excel(input_file, sheet_name='Sheet1', header=None)
    
    # Identify the header rows (rows 6 and 7 in Excel)
    # Row 6: Primary categories
    # Row 7: Specific sub-categories/units
    
    # Clean up the dataframe: drop empty rows at the start if any
    # Based on previous exploration, row 5 (index 4) contains "Marketing year"
    
    headers_row_1 = df.iloc[5].tolist()
    headers_row_2 = df.iloc[6].tolist()
    
    # Construct meaningful column names
    col_names = [
        "Marketing_Year",
        "Quarter",
        "Beginning_Stocks",
        "Production",
        "Imports",
        "Total_Supply",
        "Feed_and_Residual",
        "Food_Seed_and_Industrial",
        "Exports",
        "Total_Domestic_Use",
        "Total_Use",
        "Ending_Stocks",
        "Average_Price_Received" # Note: Unnamed 12 was Ending Stocks in exploration, need to check if pricing is there
    ]
    
    # Rename columns manually based on the structure observed
    # Column 0: Marketing Year
    # Column 1: Quarter
    # Column 2: Beginning stocks
    # Column 3: Production
    # Column 4: Imports
    # Column 5: Total supply
    # Column 6: Feed and residual
    # Column 7: Food, seed, and industrial
    # Column 8: Exports
    # Column 9: Total domestic use
    # Column 10: Total use (Domestic + Export)
    # Column 11: Ending stocks
    
    actual_cols = df.iloc[7:301].copy() # Slice the data rows
    actual_cols.columns = [
        "marketing_year", "period", "beginning_stocks", "production", "imports", 
        "total_supply", "feed_and_residual", "food_seed_industrial", "exports", 
        "total_domestic_use", "total_use", "ending_stocks", "unnamed_col"
    ]
    
    # Drop the unused last column if it's mostly empty or noise
    actual_cols = actual_cols.drop(columns=['unnamed_col'])
    
    # Forward fill Marketing Year
    actual_cols['marketing_year'] = actual_cols['marketing_year'].ffill()
    
    # Drop rows where 'period' is NaN (spacer rows)
    actual_cols = actual_cols.dropna(subset=['period'])
    
    # Clean 'period' names
    actual_cols['period'] = actual_cols['period'].astype(str).str.strip()
    
    # Filter for Annual (MY) and Quarterly (Q1-Q4)
    annual_df = actual_cols[actual_cols['period'].str.contains('MY')].copy()
    quarterly_df = actual_cols[actual_cols['period'].str.contains('Q')].copy()
    
    # Convert numeric columns to float, handling possible strings
    numeric_cols = [
        "beginning_stocks", "production", "imports", "total_supply", 
        "feed_and_residual", "food_seed_industrial", "exports", 
        "total_domestic_use", "total_use", "ending_stocks"
    ]
    
    for col in numeric_cols:
        annual_df[col] = pd.to_numeric(annual_df[col], errors='coerce')
        quarterly_df[col] = pd.to_numeric(quarterly_df[col], errors='coerce')
    
    # Save files
    annual_path = os.path.join(output_dir, 'sorghum_annual_supply_disappearance.csv')
    quarterly_path = os.path.join(output_dir, 'sorghum_quarterly_supply_disappearance.csv')
    
    annual_df.to_csv(annual_path, index=False)
    quarterly_df.to_csv(quarterly_path, index=False)
    
    print(f"Created: {annual_path}")
    print(f"Created: {quarterly_path}")

if __name__ == "__main__":
    input_path = 'e:/AI_Chilla/AI_CHILLA_2026/Kaggle_datasets/Sorghum/Sorghum.xlsx'
    output_directory = 'e:/AI_Chilla/AI_CHILLA_2026/Kaggle_datasets/Sorghum'
    refine_sorghum_data(input_path, output_directory)
