# Kaggle Dataset Metadata & SEO Guide

## Optimized Title
**Global Corn Supply & Demand Master (1975-2026) | USDA**

## AEO & SEO Optimized Description
### Overview
Unlock 50 years of agricultural history with this high-granularity dataset on **U.S. Corn Supply and Disappearance**. Sourced directly from the **USDA Economic Research Service (ERS)**, this dataset offers a detailed quarterly and annual breakdown of how one of the world's most critical commodities is produced, traded, and consumed.

### Why this Dataset?
- **Duration**: Spans from 1975 to 2026 (including latest projections).
- **Granularity**: Includes quarterly snapshots (Q1-Q4) and Marketing Year (MY) summaries.
- **Metrics**: Production, Imports, Total Supply, Feed & Residual use, Industrial Use (Biofuels/Food), Seed use, Exports, and Ending Stocks.
- **Ready for ML**: Refined and tidied for immediate use in time-series forecasting, econometric modeling, and market analysis.

### Key Analysis Questions
1. How has the surge in **biofuel production** (Industrial Use) impacted corn supply?
2. Can we forecast **ending stocks** based on early-season production and export trends?
3. How do **global export patterns** correlate with US production cycles?

## SEO Keywords
- **Primary**: Corn Supply and Demand, USDA Agriculture Data, Commodity Market Analysis, Global Food Security, Biofuel Feedstock Trends.
- **Secondary**: Crop Production Forecasting, Agricultural Economics, US Corn Exports, Grain Stocks Dataset, Time Series Forecasting Agriculture.
- **Tags**: `Agriculture`, `Economics`, `Tabular Data`, `Time Series`, `Food and Drink`.

## Methodology
### 1. Data Collection
The primary data is extracted from **USDA ERS Table 4: Corn Supply and Disappearance**. This table is the gold standard for tracking physical flows of corn in the United States and global trade impacts. Sources include the **World Agricultural Outlook Board (WAOB)** and the **National Agricultural Statistics Service (NASS)**.

### 2. Data Refinement & Preprocessing
To transform the raw Excel report into a high-quality tabular dataset, we applied the following:
- **Spatial Transformation**: Forward-filled "Marketing Year" labels to resolve merged cells.
- **Filtering**: Segregated "Quarterly" and "Marketing Year (MY)" totals to prevent double-counting in aggregations.
- **Normalization**: Standardized all units to **Million Bushels**.
- **Sanitization**: Removed extraneous informational rows and footer notes to ensure clean machine readability.

### 3. Verification
Supply equations (`Beginning Stocks + Production + Imports = Total Use + Ending Stocks`) were verified for mathematical consistency across the time-series.

## Data Source & Citation
- **Authoritative Source**: [USDA Economic Research Service (ERS)](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
- **Dataset Reference**: Corn Supply and Disappearance (Table 4)
- **Reporting Cycle**: Quarterly
- **Curated by**: Muhammad Usman, Scientific Officer

---
> [!NOTE]
> This data has been refined to handle merged cells and forward-fill marketing years, making it 100% compatible with Pandas and other data science tools.
