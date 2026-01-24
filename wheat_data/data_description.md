# USDA Wheat Farming: Costs, Returns & Trends (Historical)

## Dataset Description

### Context
Understanding the economics of agriculture is crucial for policy making, investment, and farm management. This dataset, curated by **Muhammad Usman (Scientific Officer)** and sourced from the USDA Economic Research Service, provides a deep dive into the costs and returns of Wheat production in the United States. It offers granular data across various regions and cost categories, making it a goldmine for agricultural economists and data analysts.

### Content
This dataset tracks the economic performance of US wheat farms over time. It answers critical questions about the profitability of farming and the rising costs of inputs.
**Key metrics include:**
- **Gross Value of Production:** Revenue from grain and by-products.
- **Operating Costs:** Seed, Fertilizer, Chemicals, Fuel, Repair, etc.
- **Allocated Overhead Costs:** Hired labor, Unpaid labor opportunity cost, Capital recovery, Land rent, Taxes, etc.
- **Regional Breakdown:** US Total, Heartland, Northern Great Plains, Prairie Gateway, Southern Seaboard, etc.

### Dataset Coverage
**Temporal Coverage:**
- **Period:** 1998 to 2024 (Annual Data)
- **Frequency:** Yearly estimates updated by USDA.

**Geospatial Coverage:**
- **Country:** United States
- **Regions:** The dataset covers the national average ("U.S. total") and major production regions including:
    - Heartland
    - Northern Great Plains
    - Prairie Gateway
    - Northern Crescent
    - Southern Seaboard
    - Basin and Range
    - Fruitful Rim
    - Mississippi Portal


### Data Dictionary (Column Descriptions)
| Column | Description |
| :--- | :--- |
| `commodity` | The crop type (Wheat). |
| `category` | High-level grouping (e.g., Gross value of production, Operating costs). |
| `item` | Specific cost or return item (e.g., Fertilizer, Seed, Hired labor). |
| `item2` | Detailed specification of the item (if applicable). |
| `units` | Unit of measurement (e.g., Dollars per planted acre). |
| `size` | Operation scale (Standardized to 'All sizes'). |
| `region` | Geographic region (e.g., United States, Heartland). |
| `year` | Year of the record. |
| `value` | The recorded monetary value or quantity. |


### Provenance & Data Processing
**Source Origin:**
The data is officially sourced from the **USDA Economic Research Service (ERS)** "Commodity Costs and Returns" data product. The primary underlying source is the **Agricultural Resource Management Survey (ARMS)**, which collects data on farm financial conditions and production practices.

**Collection & Transformation Pipeline:**
1.  **Extraction:** The original dataset was acquired as an Excel file (`WheatCostReturn.xlsx`) directly from the USDA ERS website. We extracted the specific "Data sheet (machine readable)" tab designed for analysis.
2.  **Cleaning:**
    *   **Header Standardization:** Original column headers were converted to `snake_case` (e.g., "Gross value of production" $\rightarrow$ `gross_value_of_production`) to make them programmer-friendly.
    *   **Sanitization:** Empty rows and null entries were removed to ensure data integrity.
    *   **Deduplication:** The dataset was checked for duplicate records to prevent skewed analysis.
3.  **Formatting:** The final output was saved as a standard **CSV** file (`final_wheat_data.csv`) using UTF-8 encoding for maximum compatibility with tools like Python (Pandas), R, and Excel.

### Acknowledgements
This data is public domain data sourced from the **USDA Economic Research Service (ERS)**.
*   **Landing Page:** [USDA Commodity Costs and Returns](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
*   **Direct Download:** [WheatCostReturn.xlsx](https://www.ers.usda.gov/webdocs/DataFiles/47913/WheatCostReturn.xlsx)

### Inspiration
- **profitability Trends:** How have fertilizer costs impacted wheat farmer profitability over the last 20 years?
- **Regional Efficiency:** Which region in the US is the most cost-efficient for wheat production?
- **Economic correlation:** Correlate these costs with global wheat prices or inflation rates.
