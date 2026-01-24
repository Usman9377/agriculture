# USDA Wheat Dataset: Technical Guide & Documentation

**File:** `dataset_guide.md`
**Dataset File:** `final_wheat_data.csv`
**Author:** Muhammad Usman, Scientific Officer

## 1. Executive Summary
This dataset provides a longitudinal economic analysis of wheat production in the United States. It details the costs (operating and overhead) and returns (gross value) associated with wheat farming from a historical perspective (survey base years 1998, 2004, etc.) up to the most recent data points.

## 2. File Specifications
- **Format:** Comma Separated Values (CSV)
- **Encoding:** UTF-8
- **Row Count:** (Approx. 6000+)
- **Column Count:** 12

## 3. Data Dictionary
| Column Name | Data Type | Description | Values / Examples |
| :--- | :--- | :--- | :--- |
| `commodity` | String | The crop identifier. | `Wheat` |
| `category` | String | High-level financial category. | `Gross value of production`, `Operating costs`, `Allocated overhead` |
| `item` | String | Specific line item for the category. | `Seed`, `Fertilizer`, `Hired labor`, `Taxes and insurance` |
| `item2` | String | Detailed description or sub-item. | `Primary product, grain`, `Secondary product, straw`, `Canal water` |
| `units` | String | Unit of measurement for the value. | `Dollars per planted acre`, `Bushels per planted acre` |
| `size` | String | Farm enterprise size. | `All sizes` |
| `region` | String | Geographic scope of the data. | `United States`, `Heartland`, `Prairie Gateway`, `Northern Great Plains` |
| `country` | String | Country code. | `US` |
| `year` | Integer | The production year. | `1998`, `2015`, `2020` |
| `value` | Float | The financial value or quantity. | `150.50`, `30.2` |
| `survey_base_year`| String | The base year survey weighted for the estimate.| `Base survey of 1998` |
| `note` | String | Qualifier notes (rarely used). | `NaN` or text notes |

## 4. Methodology & Data Sources
- **Source:** USDA Economic Research Service (ERS) Commodity Costs and Returns.
- **Collection Method:** Data is derived from the Agricultural Resource Management Survey (ARMS). ARMS is the USDA's primary source of information on the financial condition, production practices, and resource use of America's farm businesses.
- **Processing:** The raw data was extracted from the "Data sheet (machine readable)" tab of the official USDA Excel file. Column names were standardized to snake_case for easier programming access.

## 5. Usage & Analysis Examples
### Loading Data (Python/Pandas)
```python
import pandas as pd
df = pd.read_csv('final_wheat_data.csv')
```

### Example 1: Calculate Profit Margin
```python
# Filter for US Total
us_data = df[df['region'] == 'United States']

# Get returns and costs
gross_return = us_data[us_data['category'] == 'Gross value of production'].groupby('year')['value'].sum()
total_cost = us_data[us_data['category'] == 'Total listed costs'].groupby('year')['value'].sum()

# Calculate margin
margin = gross_return - total_cost
print(margin.head())
```

### Example 2: Fertilizer Cost Analysis
```python
fertilizer_cost = df[
    (df['region'] == 'United States') & 
    (df['item'] == 'Fertilizer')
].set_index('year')['value']

fertilizer_cost.plot(title='US Average Wheat Fertilizer Cost per Acre')
```

## 6. Citation
If you use this dataset in your research or analysis, please cite:
> **USDA Economic Research Service.** (2024). *Commodity Costs and Returns*. Retrieved from [ers.usda.gov](https://www.ers.usda.gov/data-products/commodity-costs-and-returns).
