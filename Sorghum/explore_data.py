import pandas as pd

def explore_excel(file_path):
    try:
        xl = pd.ExcelFile(file_path)
        print(f"Sheet names: {xl.sheet_names}")
        for sheet in xl.sheet_names:
            print(f"\n--- Sheet: {sheet} ---")
            df = pd.read_excel(file_path, sheet_name=sheet, nrows=10)
            print(df.head())
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    explore_excel('e:/AI_Chilla/AI_CHILLA_2026/Kaggle_datasets/Sorghum/Sorghum.xlsx')
