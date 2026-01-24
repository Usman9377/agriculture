# USDA Barley Supply and Disappearance Dataset (1975-2026)

## 📊 Dataset Overview

This comprehensive dataset provides **51 years of annual barley supply and disappearance statistics** from the United States Department of Agriculture (USDA) Economic Research Service (ERS). The data spans from the 1975/76 marketing year through 2025/26, offering valuable insights into barley production, trade, consumption patterns, and stock levels.

**Perfect for:** Agricultural economists, data science students, market analysts, policy researchers, and anyone interested in understanding U.S. barley market dynamics.

---

## 🎯 Why This Dataset?

- **Long-term Historical Data**: 51 years of consistent annual measurements
- **Comprehensive Coverage**: Complete supply chain from production to consumption
- **Official Source**: Directly from USDA ERS, the authoritative source for agricultural statistics
- **Clean & Ready**: Pre-processed and validated for immediate analysis
- **Beginner-Friendly**: Well-documented with clear column names and units

---

## 📋 Data Dictionary

The dataset contains **12 columns** with all values measured in **million bushels**:

| Column Name | Description | Unit |
|------------|-------------|------|
| **Marketing_Year** | Agricultural marketing year (June-May) | Format: YYYY/YY |
| **Beginning_Stocks** | Barley stocks at the start of the marketing year | Million bushels |
| **Production** | Total barley produced during the marketing year | Million bushels |
| **Imports** | Barley imported from other countries | Million bushels |
| **Total_Supply** | Sum of beginning stocks, production, and imports | Million bushels |
| **Food_Alcohol_Industrial** | Barley used for food, alcohol production, and industrial purposes | Million bushels |
| **Seed_Use** | Barley used for planting/seed purposes | Million bushels |
| **Feed_Residual** | Barley used for animal feed and residual uses | Million bushels |
| **Total_Domestic_Use** | Sum of all domestic consumption categories | Million bushels |
| **Exports** | Barley exported to other countries | Million bushels |
| **Total_Use** | Sum of total domestic use and exports | Million bushels |
| **Ending_Stocks** | Barley stocks remaining at the end of the marketing year | Million bushels |

### 🔍 Understanding Marketing Year

The **marketing year** for barley runs from **June through May** of the following calendar year. For example:
- **1975/76** = June 1975 through May 1976
- **2025/26** = June 2025 through May 2026

This timing aligns with the barley harvest season and market cycles.

---

## 📊 Dataset Statistics

- **Total Records**: 51 annual observations
- **Time Period**: 1975/76 to 2025/26
- **Data Completeness**: 100% (no missing values)
- **File Format**: CSV (Comma-Separated Values)
- **File Size**: ~5 KB

### Key Insights from the Data:

- **Average Annual Production**: 312.6 million bushels
- **Production Range**: 120.6 to 608.5 million bushels
- **Average Exports**: 40.2 million bushels
- **Primary Use**: Feed and residual (largest consumption category)

---

## 🚀 Getting Started (For Beginners)

### Quick Start with Python

```python
import pandas as pd

# Load the dataset
df = pd.read_csv('barley_refined.csv')

# View first few rows
print(df.head())

# Get basic statistics
print(df.describe())

# Plot production over time
import matplotlib.pyplot as plt
plt.figure(figsize=(12, 6))
plt.plot(df['Marketing_Year'], df['Production'])
plt.title('U.S. Barley Production Over Time')
plt.xlabel('Marketing Year')
plt.ylabel('Production (Million Bushels)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

### Analysis Ideas for Beginners

1. **Trend Analysis**: How has barley production changed over the past 50 years?
2. **Trade Balance**: Calculate net exports (Exports - Imports) over time
3. **Consumption Patterns**: Compare different use categories (food vs. feed vs. seed)
4. **Supply-Demand Balance**: Analyze the relationship between supply and total use
5. **Stock Management**: Study how ending stocks fluctuate with production levels
6. **Volatility Analysis**: Identify years with significant production changes

---

## 📈 Use Cases

### Academic Research
- Agricultural economics studies
- Food security analysis
- Market dynamics research
- Time series forecasting practice

### Industry Applications
- Market trend analysis
- Supply chain planning
- Price forecasting models
- Risk assessment

### Data Science Learning
- Time series analysis
- Exploratory Data Analysis (EDA)
- Data visualization practice
- Statistical modeling
- Machine learning for forecasting

---

## 🔧 Data Refinement Methodology

### Source Data
- **Original File**: BARLEY.xlsx from USDA ERS
- **Source URL**: https://www.ers.usda.gov/data-products/commodity-costs-and-returns

### Refinement Process

1. **Data Extraction**: Extracted annual (Marketing Year) data from the raw Excel file
2. **Header Mapping**: Converted generic column names to descriptive, standardized names
3. **Data Type Conversion**: Converted all numeric columns to float format
4. **Quality Validation**: Verified data completeness and accuracy
5. **Format Standardization**: Exported to CSV for universal compatibility

### Data Quality Assurance
- ✅ No missing values in any column
- ✅ All numeric values validated
- ✅ Marketing years verified for continuity
- ✅ Cross-checked against USDA source documentation
- ✅ Logical consistency verified (e.g., Total_Supply = Beginning_Stocks + Production + Imports)

---

## 📚 Source & Citation

### Data Source
**United States Department of Agriculture (USDA)**  
**Economic Research Service (ERS)**  
Commodity Costs and Returns Data Product

**Official Source URL**: https://www.ers.usda.gov/data-products/commodity-costs-and-returns

### How to Cite This Dataset

**APA Format**:
```
U.S. Department of Agriculture, Economic Research Service. (2026). 
Barley: Supply and Disappearance [Data set]. Retrieved from 
https://www.ers.usda.gov/data-products/commodity-costs-and-returns
```

**MLA Format**:
```
United States Department of Agriculture, Economic Research Service. 
"Barley: Supply and Disappearance." Commodity Costs and Returns, 2026, 
www.ers.usda.gov/data-products/commodity-costs-and-returns.
```

### Data Provenance
- **Original Publisher**: USDA Economic Research Service
- **Data Collection**: Official USDA agricultural statistics program
- **Update Frequency**: Updated periodically by USDA ERS
- **Reliability**: Government-verified official statistics
- **Dataset Curator**: Muhammad Usman, Scientific Officer

---

## 📝 Data Limitations & Considerations

1. **Projections**: Recent years may include projected/estimated values
2. **Revisions**: USDA may revise historical data as new information becomes available
3. **Scope**: Data covers U.S. barley only (not global)
4. **Aggregation**: Annual data only; quarterly data not included in this refined version

---

## 🤝 Contributing & Feedback

Found an issue or have suggestions? This dataset is part of a larger effort to make agricultural data more accessible. Feedback is welcome!

---

## 📄 License

This dataset is derived from U.S. government public domain data. The USDA ERS data is free to use without restriction. Please cite the original source when using this data.

---

## 👨‍🔬 About the Curator

**Muhammad Usman**  
Scientific Officer  
Specializing in agricultural data analysis and visualization

---

## 🔗 Related Resources

- [USDA ERS Homepage](https://www.ers.usda.gov/)
- [Commodity Costs and Returns](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)
- [USDA NASS Quick Stats](https://quickstats.nass.usda.gov/)

---

**Last Updated**: January 2026  
**Version**: 1.0
