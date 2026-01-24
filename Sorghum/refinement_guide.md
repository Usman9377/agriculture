# Sorghum Dataset Refinement Guide

This document outlines the systematic process used to transform the raw USDA Economic Research Service (ERS) Sorghum data into a structured format suitable for analysis and Kaggle.

## Source Information
- **Source**: [USDA Economic Research Service (ERS) - Commodity Costs and Returns](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
- **Dataset**: Sorghum Supply and Disappearance (Table 5)
- **Author**: Muhammad Usman, Scientific Officer

## Refinement Methodology

### 1. Initial Data Assessment
The raw `Sorghum.xlsx` file contained a complex multi-level header structure and combined both quarterly and annual (Marketing Year) data in a single sheet. Spacer rows and footers were also present.

### 2. Header and Structure Normalization
- **Multi-line Headers**: Unified the two-row header into a single, descriptive column name (e.g., `Beginning Stocks` + `Million Bushels` -> `beginning_stocks`).
- **Missing Year Values**: Used forward-filling logic to populate high-level "Marketing Year" labels down to their corresponding quarterly rows.

### 3. Data Segregation
To simplify the analysis for beginners, the dataset was split into two distinct CSV files:
- **`sorghum_annual_supply_disappearance.csv`**: Contains summarized totals for each Marketing Year (September-August).
- **`sorghum_quarterly_supply_disappearance.csv`**: Contains detailed quarterly breakdowns (Q1-Q4).

### 4. Cleaning and Conversion
- **Numeric Conversion**: All statistical values were converted to float types, with non-numeric entries (like footnotes or spacers) handled as NaN and subsequently cleaned.
- **Trimming**: Removed leading and trailing whitespaces from the "Period" and "Marketing Year" labels.

## Data Dictionary (Key Columns)
| Column Name | Description | Unit |
| :--- | :--- | :--- |
| `marketing_year` | The USDA marketing year (Sept-Aug) | Year Range |
| `period` | Quarter (Q1-Q4) or Marketing Year (MY) | ID |
| `beginning_stocks` | Initial sorghum stocks at the start of the period | Million Bushels |
| `production` | Total sorghum produced | Million Bushels |
| `total_supply` | Sum of Beginning Stocks, Production, and Imports | Million Bushels |
| `total_use` | Total disappearing sorghum (Domestic + Export) | Million Bushels |
| `ending_stocks` | Remaining stocks at the end of the period | Million Bushels |

---
*Created by Muhammad Usman, Scientific Officer*
