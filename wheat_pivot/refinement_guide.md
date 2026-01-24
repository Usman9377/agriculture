# Refinement Guide: USDA Wheat Costs and Returns Data

This document details the methodology and provenance for the refined Wheat Costs and Returns dataset, prepared for Kaggle.

## 1. Provenance (Data Source)
- **Source**: USDA Economic Research Service (ERS)
- **Original Dataset**: Commodity Costs and Returns
- **Link**: [https://www.ers.usda.gov/data-products/commodity-costs-and-returns](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
- **Access Date**: January 18, 2026

## 2. Methodology (Data Transformation)
The raw data was provided in a complex "wide" pivot table format with multi-level headers. The following steps were taken to refine the data:

### Extraction & Cleaning
1. **Header Parsing**: Correctly identified Row 2 as the year header row and Row 4 as the start of itemized data.
2. **Reshaping (Tidying)**: Transformed the data from a wide format (each year as a column) to a long/tidy format (each year-item pair as a row).
3. **Values Cleaning**: Stripped commas and whitespace from numeric values, converting them to consistent floats.

### Simplification & Mapping
To make the data "short and easily understandable" for beginner analysts, we:
1. **Feature Selection**: Kept only the most critical financial indicators (Revenue, Operating Costs, Profit, Seed/Fertilizer/Energy/Labor/Land costs).
2. **Human-Readable Names**: Renamed technical USDA terms to intuitive labels:
   - `Gross value of production` → `Total Revenue`
   - `Total, operating costs` → `Total Operating Cost`
   - `Value of production less total costs listed` → `Net Profit/Loss`
3. **Format**: Pivoed the final tidy data back into a structured table where each row represents a single year, making it ideal for time-series analysis.

## 3. Data Dictionary
| Column Name | Description |
| :--- | :--- |
| **Year** | The calendar year of the data. |
| **Total Revenue** | The total gross value of wheat production ($ per acre). |
| **Total Operating Cost** | Sum of all variable costs (Seed, Fertilizer, etc.). |
| **Total Production Cost** | Sum of operating costs plus allocated overhead. |
| **Net Profit/Loss** | The final economic return (Total Revenue - Total Production Cost). |
| **Fertilizer Cost** | Specifically, the cost of fertilizers used. |
| **Energy Cost** | Cost of fuel, lube, and electricity. |
| **Labor Cost** | Hired labor costs. |
| **Land Cost** | Opportunity cost of land (rental rate). |

---
**Author**: Muhammad Usman, Scientific Officer
