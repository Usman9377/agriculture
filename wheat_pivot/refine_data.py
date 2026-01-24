import pandas as pd
import numpy as np

def clean_wheat_data(input_path, output_path):
    print(f"Reading {input_path}...")
    # Read with header=None to manually parse
    df = pd.read_excel(input_path, header=None)
    
    # Based on inspection:
    # Row 2 (index 2) contains years starting from col 1
    # Row 4 (index 4) onwards contains items and values
    years_row = 2
    items_start_row = 4
    
    years_raw = df.iloc[years_row].values[1:]
    
    data = []
    for i in range(items_start_row - 1, len(df)): # Start from item row
        item_name = df.iloc[i, 0]
        if pd.isna(item_name) or str(item_name).strip() == "":
            continue
        
        item_name = str(item_name).strip()
        
        for j, year_raw in enumerate(years_raw):
            try:
                if pd.isna(year_raw): continue
                year = int(float(year_raw))
            except:
                continue
                
            val = df.iloc[i, j+1]
            try:
                if isinstance(val, str):
                    val = val.replace(',', '').strip()
                val = float(val)
            except:
                val = np.nan
                
            data.append({
                'Year': year,
                'Item': item_name,
                'Value': val
            })
            
    if not data:
        print("Error: No data extracted.")
        return
        
    raw_df = pd.DataFrame(data)
    
    # Mapping
    item_mapping = {
        'Gross value of production': 'SKIP',
        'Primary product, grain': 'Grain Revenue',
        'Secondary product, silage/straw/grazing': 'Secondary Revenue',
        'Total, gross value of production': 'Total Revenue',
        'Operating costs': 'SKIP',
        'Seed': 'Seed Cost',
        'Fertilizer ': 'Fertilizer Cost',
        'Chemicals': 'Chemical Cost',
        'Custom services': 'Custom Services Cost',
        'Fuel, lube, and electricity': 'Energy Cost',
        'Repairs': 'Repair Cost',
        'Interest on operating capital': 'Interest Cost',
        'Total, operating costs': 'Total Operating Cost',
        'Allocated overhead': 'SKIP',
        'Hired labor': 'Labor Cost',
        'Opportunity cost of unpaid labor': 'Unpaid Labor Cost',
        'Capital recovery of machinery and equipment': 'Equipment Cost',
        'Opportunity cost of land (rental rate)': 'Land Cost',
        'Taxes and insurance': 'Taxes & Insurance',
        'General farm overhead': 'General Overhead',
        'Total, allocated overhead': 'Total Overhead',
        'Total, costs listed': 'Total Production Cost',
        'Value of production less total operating costs': 'Net Above Operating',
        'Value of production less total costs listed': 'Net Profit/Loss'
    }
    
    raw_df['Item_Clean'] = raw_df['Item'].map(lambda x: item_mapping.get(x, x))
    raw_df = raw_df[raw_df['Item_Clean'] != 'SKIP']
    
    # Pivot
    tidy_df = raw_df.pivot_table(index='Year', columns='Item_Clean', values='Value', aggfunc='first').reset_index()
    
    # Selection
    final_cols = [
        'Year', 'Total Revenue', 'Total Operating Cost', 
        'Total Production Cost', 'Net Profit/Loss', 'Seed Cost', 
        'Fertilizer Cost', 'Energy Cost', 'Labor Cost', 'Land Cost'
    ]
    available_cols = [c for c in final_cols if c in tidy_df.columns]
    tidy_df = tidy_df[available_cols]
    
    # Sort
    tidy_df = tidy_df.sort_values('Year', ascending=False)
    
    print(f"Final dataset: {tidy_df.shape}")
    tidy_df.to_csv(output_path, index=False)
    print(tidy_df.head())

if __name__ == "__main__":
    input_file = r"e:\AI_Chilla\AI_CHILLA_2026\Kaggle_datasets\wheat_pivot\wheat pivot.xlsx"
    output_file = r"e:\AI_Chilla\AI_CHILLA_2026\Kaggle_datasets\wheat_pivot\wheat_costs_refined.csv"
    clean_wheat_data(input_file, output_file)
