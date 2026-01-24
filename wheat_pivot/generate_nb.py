import nbformat as nbf
import os

def create_notebook(output_path):
    nb = nbf.v4.new_notebook()
    
    # Title & Introduction
    nb.cells.append(nbf.v4.new_markdown_cell("""
# <div style="background-color: #8b4513; color: white; padding: 20px; text-align: center; border-radius: 10px;"> US Wheat Production: Costs, Returns & Profitability Analysis (1998-2024) </div>

### 🔬 Author: Muhammad Usman, Scientific Officer
---

## 📌 Introduction
This notebook provides a comprehensive **Exploratory Data Analysis (EDA)** of the Wheat Costs and Returns dataset. Prepared originally by the **USDA Economic Research Service (ERS)** and refined for this analysis, this data covers the financial health of wheat production in the US over the last 26 years.

### Key Objectives:
1. Understand the **trends in revenue and costs** over time.
2. Identify the **major cost drivers** in wheat production.
3. Analyze the **net profitability** and its volatility.
"""))

    # Setup cell
    nb.cells.append(nbf.v4.new_code_cell("""
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt

# Styling for Plots
pd.set_option('display.max_columns', None)
template = 'plotly_dark' # Premium aesthetic
"""))

    # Load Data
    nb.cells.append(nbf.v4.new_markdown_cell("## 1. Data Loading & Inspection"))
    nb.cells.append(nbf.v4.new_code_cell("""
df = pd.read_csv('wheat_costs_refined.csv')
print(f"Dataset Shape: {df.shape}")
df.head()
"""))

    # Descriptive Statistics
    nb.cells.append(nbf.v4.new_markdown_cell("""
## 2. Descriptive Statistics
Let's look at the summary statistics to understand the average revenue, costs, and profit margins.
"""))
    nb.cells.append(nbf.v4.new_code_cell("""
summary_stats = df.describe().T
summary_stats
"""))

    # Visualization 1: Time Series Revenue vs Cost
    nb.cells.append(nbf.v4.new_markdown_cell("""
## 3. Financial Trends: Revenue vs. Production Costs
Is wheat production becoming more expensive? How does revenue compare to the total cost?
"""))
    nb.cells.append(nbf.v4.new_code_cell("""
fig = px.line(df, x='Year', y=['Total Revenue', 'Total Production Cost'], 
              title='Annual Revenue vs. Total Production Cost',
              labels={'value': 'USD per Acre', 'variable': 'Category'},
              template=template)
fig.update_layout(hovermode='x unified')
fig.show()
"""))

    # Interpretation 1
    nb.cells.append(nbf.v4.new_markdown_cell("""
**Interpretation:** 
The graph shows a significant rise in both revenue and costs over the decades. A key observation is the narrowing gap between revenue and costs in certain years, which directly impacts the net profit for farmers.
"""))

    # Visualization 2: Net Profit/Loss analysis
    nb.cells.append(nbf.v4.new_markdown_cell("""
## 4. Net Profitability Over Time
Profitability is the most critical metric for any agricultural enterprise.
"""))
    nb.cells.append(nbf.v4.new_code_cell("""
fig = px.bar(df, x='Year', y='Net Profit/Loss', 
             title='Annual Net Profit/Loss ($ per Acre)',
             color='Net Profit/Loss',
             color_continuous_scale='RdYlGn',
             template=template)
fig.add_hline(y=0, line_dash="dash", line_color="white")
fig.show()
"""))

    # Interpretation 2
    nb.cells.append(nbf.v4.new_markdown_cell("""
**Interpretation:**
Positive green bars indicate profit, while red bars indicate losses. Note the high volatility; wheat production often faces periods of economic loss, highlighting the risks involved in agricultural commodities.
"""))

    # Visualization 3: Cost Drivers (Sunburst or Pie-like)
    nb.cells.append(nbf.v4.new_markdown_cell("""
## 5. Major Cost Drivers (2024 Breakdown)
What costs the most? Let's break down the operating costs for the most recent year.
"""))
    nb.cells.append(nbf.v4.new_code_cell("""
latest_year = df[df['Year'] == df['Year'].max()].iloc[0]
costs = {
    'Category': ['Seed', 'Fertilizer', 'Energy', 'Labor', 'Land'],
    'Value': [latest_year['Seed Cost'], latest_year['Fertilizer Cost'], 
              latest_year['Energy Cost'], latest_year['Labor Cost'], latest_year['Land Cost']]
}
cost_df = pd.DataFrame(costs)

fig = px.pie(cost_df, values='Value', names='Category', 
             title=f'Operating Cost Breakdown ({int(latest_year["Year"])})',
             hole=0.4, # Donut chart for premium look
             template=template)
fig.update_traces(textinfo='percent+label')
fig.show()
"""))

    # Final Conclusion
    nb.cells.append(nbf.v4.new_markdown_cell("""
## 📝 Conclusion & Summary
1. **Rising Inputs**: Production costs show a long-term upward trend, driven significantly by **Fertilizer and Energy/Land costs**.
2. **Profit Volatility**: Wheat farming is highly volatile, with many years resulting in net economic losses.
3. **Strategic Insight**: To improve profitability, analysts should focus on optimizing fertilizer and energy usage, as these represent large portions of the operating budget.

---
**Thank you for exploring this dataset!**
"""))

    with open(output_path, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print(f"Notebook created at {output_path}")

if __name__ == "__main__":
    out_file = r"e:\AI_Chilla\AI_CHILLA_2026\Kaggle_datasets\wheat_pivot\wheat_analysis.ipynb"
    create_notebook(out_file)
