# Project Walkthrough: USDA Wheat Analysis

## 1. Data Refinement Process
We started with the raw Excel file from the USDA (`WheatCostReturn.xlsx`).
- **Script:** `process_data.py` was used to extract the "Data sheet (machine readable)".
- **Cleaning:**
  - Column names were standardized to snake_case (e.g., `Gross value of production` -> `gross_value_of_production` -> `category`).
  - Empty rows and duplicates were removed.
  - Data types were harmonized.
- **Result:** The clean dataset is saved as **`final_wheat_data.csv`**.

## 2. Project Files & Artifacts
All necessary files for your Kaggle dataset upload are now ready in this directory:

### Data
- **`final_wheat_data.csv`**: The main dataset file to upload.

### Documentation (for Kaggle)
- **`data_description.md`**: Contains the "About Dataset" content. Copy-paste this into the Kaggle description box. It includes the Title, Context, Content, and Data Dictionary.
- **`link_data.md`**: The original reference link.

### Analysis
- **`wheat_analysis.ipynb`**: A premium Exploratory Data Analysis (EDA) notebook.
  - **Action:** Upload this as a "New Notebook" (Kernel) on Kaggle.
  - **Features:** High-quality, interactive visualizations using **Plotly**. Includes time-series trends, regional productivity distribution (box plots), expenditure pie charts, and categorical correlation heatmaps. 
  - **Logic:** Fully documented with interpretations by Muhammad Usman, Scientific Officer.

### Assets
- **Cover Image**: I have generated a premium cover image for your dataset (`us_wheat_economics_cover.png`) which you can find in the artifacts directory.
- **`image_prompt.txt`**: The specific prompt used to generate the cover image.

## 3. Usage Guide
1. **Upload Data:** Go to Kaggle -> Datasets -> New Dataset -> Upload `final_wheat_data.csv`.
2. **Add Metadata:** Use the title from `data_description.md`: **"USDA Wheat Farming: Costs, Returns & Trends (Historical)"**.
3. **Add Description:** Paste the content of `data_description.md` into the description field.
4. **Add Image:** Generate an image using `image_prompt.txt` and upload it as the cover image.
5. **Create Kernel:** Once the dataset is public, create a new notebook on Kaggle and upload `wheat_analysis.ipynb` to show users how to analyze the data.
