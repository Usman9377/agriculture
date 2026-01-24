# Corn Data Refinement Guide

This guide documents the transformation of raw USDA Corn Supply and Disappearance data into a machine-readable format suitable for Kaggle and advanced data analysis.

## Dataset Source
- **Original File**: `Corn.xlsx` (USDA ERS Table 4)
- **Primary Source**: [USDA Economic Research Service](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
- **Time Range**: 1975 to 2026 (Projected)

## Refinement Process

### 1. Structure Analysis
The raw Excel file used a human-readable layout:
- Sub-headings for each Marketing Year.
- Quarters (Q1-Q4) and Annual totals (MY) as sub-rows.
- Merged cells for Year labels.
- Footer notes at the bottom.

### 2. Cleaning Steps
We performed the following programmatic transformations:

1. **Header Identification**: Skipped the title row and mapped the second row as the primary header.
2. **Forward Filling**: The `Marketing Year` column contained values only on the first row of each block. We used forward-filling to propagate the year to all corresponding quarterly rows.
3. **Filtering**:
    - Removed empty spacer rows.
    - Removed footer notes (rows containing "1/", "2/", or "Source:").
4. **Data Typing**: 
    - Converted all supply/demand metrics to `float64`.
    - Sanitized string columns for `Quarter` and `Marketing Year`.
5. **Validation**:
    - Ensured "Total Supply" matches the sum of components.
    - Handled "zero" production in non-harvest quarters.

## Column Definitions
| Column Name | Description | Unit |
| :--- | :--- | :--- |
| `marketing_year` | The 12-month period for corn (Sept-Aug) | Period |
| `quarter_period` | Q1 (Sept-Nov), Q2, Q3, Q4, or MY (Annual) | Category |
| `beginning_stocks` | Inventory held at the start of the period | Million Bushels |
| `production` | Total corn harvested (primarily in Q1) | Million Bushels |
| `imports` | Corn brought in from foreign markets | Million Bushels |
| `total_supply` | Sum of stocks, production, and imports | Million Bushels |
| `industrial_use` | Food, Alcohol, and Industrial processing | Million Bushels |
| `seed_use` | Corn kept for future planting | Million Bushels |
| `feed_residual` | Livestock feed and unaccounted loss | Million Bushels |
| `total_domestic_use`| Sum of industrial, seed, and feed use | Million Bushels |
| `exports` | Corn sold to international markets | Million Bushels |
| `total_use` | Sum of domestic use and exports | Million Bushels |
| `ending_stocks` | Inventory remaining at the end of the period | Million Bushels |

## Usage for Beginners
- For **Trend Analysis**, filter by `quarter_period == 'MY September-August'`.
- For **Seasonality**, compare `Q1` through `Q4` within the same `marketing_year`.
- **Note**: `beginning_stocks` of one period should equal `ending_stocks` of the previous period.

---
**Author**: Muhammad Usman, Scientific Officer
**Refinement Date**: January 21, 2026
