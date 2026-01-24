import nbformat as nbf
import pandas as pd

def create_notebook(output_path):
    nb = nbf.v4.new_notebook()
    
    cells = []
    
    # Header
    cells.append(nbf.v4.new_markdown_cell("""# 🌾 US Sorghum Supply & Disappearance Analysis (1975-2025)
### Comprehensive EDA and Market Trends
**Author**: Muhammad Usman, Scientific Officer  
**Source**: [USDA ERS - Commodity Costs and Returns](https://www.ers.usda.gov/data-products/commodity-costs-and-returns)

---

## 1. Introduction
This notebook provides a detailed Exploratory Data Analysis (EDA) of the US Sorghum market. Sorghum is an versatile grain used for animal feed, human consumption, and bio-industrial applications. We will explore decades of supply and demand data to identify key trends and shifts in the agricultural landscape."""))

    # Imports
    cells.append(nbf.v4.new_code_cell("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

# Set plotting style
plt.style.use('fivethirtyeight')
sns.set_palette("viridis")
"""))

    # Data Loading
    cells.append(nbf.v4.new_markdown_cell("## 2. Data Loading & Inspection"))
    cells.append(nbf.v4.new_code_cell("""# Load the annual dataset
df_annual = pd.read_csv('sorghum_annual_supply_disappearance.csv')

# Look at the first few rows
df_annual.head()"""))

    # Summary Statistics
    cells.append(nbf.v4.new_markdown_cell("""## 3. Descriptive Statistics
Let's look at the basic statistics of our key indicators (Million Bushels)."""))
    cells.append(nbf.v4.new_code_cell("""df_annual.describe().T"""))

    # Key Insights Calculation
    cells.append(nbf.v4.new_markdown_cell("""### 💡 Key Insight: Average Production
The average annual sorghum production over the last ~50 years has been approximately **{:.0f} million bushels**.
""".format(pd.read_csv('e:/AI_Chilla/AI_CHILLA_2026/Kaggle_datasets/Sorghum/sorghum_annual_supply_disappearance.csv')['production'].mean())))

    # Supply Trend Visualization
    cells.append(nbf.v4.new_markdown_cell("## 4. Supply Components (Production vs. Ending Stocks)"))
    cells.append(nbf.v4.new_code_cell("""# Interactive Time Series Analysis
fig = px.line(df_annual, x='marketing_year', y=['production', 'ending_stocks'], 
              title='US Sorghum Production vs. Ending Stocks Over Time',
              labels={'value': 'Million Bushels', 'marketing_year': 'Marketing Year'},
              color_discrete_sequence=['#2ecc71', '#e74c3c'],
              template='plotly_white')

fig.update_layout(hovermode='x unified', legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
fig.show()"""))

    # Supply Composition - Stacked Area Chart
    cells.append(nbf.v4.new_markdown_cell("## 5. Supply Composition Analysis\nHow is the total supply built each year?"))
    cells.append(nbf.v4.new_code_cell("""# Stacked Area Chart for Supply
fig_area = px.area(df_annual, x='marketing_year', y=['beginning_stocks', 'production', 'imports'],
                   title='US Sorghum Supply Composition Over Time',
                   labels={'value': 'Million Bushels', 'marketing_year': 'Marketing Year', 'variable': 'Component'},
                   template='plotly_white')
fig_area.update_layout(hovermode='x unified')
fig_area.show()"""))

    # Domestic vs Export Visualization
    cells.append(nbf.v4.new_markdown_cell("""## 6. Usage Breakdown: Domestic Use vs. Exports
Understanding where US sorghum goes is crucial for market analysis."""))
    cells.append(nbf.v4.new_code_cell("""# Create a stacked bar chart for usage
fig2 = go.Figure(data=[
    go.Bar(name='Domestic Use', x=df_annual['marketing_year'], y=df_annual['total_domestic_use'], marker_color='#3498db'),
    go.Bar(name='Exports', x=df_annual['marketing_year'], y=df_annual['exports'], marker_color='#9b59b6')
])

fig2.update_layout(barmode='stack', title='US Sorghum Usage Breakdown (Domestic vs. Export)',
                  xaxis_title='Marketing Year', yaxis_title='Million Bushels',
                  template='plotly_white')
fig2.show()"""))

    # Growth Rate Analysis
    cells.append(nbf.v4.new_markdown_cell("## 7. Year-over-Year Growth Rate\nAnalyzing the volatility in Production and Exports."))
    cells.append(nbf.v4.new_code_cell("""# Calculate percentage change
df_annual['prod_growth'] = df_annual['production'].pct_change() * 100
df_annual['export_growth'] = df_annual['exports'].pct_change() * 100

fig_growth = px.line(df_annual, x='marketing_year', y=['prod_growth', 'export_growth'],
                     title='Year-over-Year Growth Rate (%) of Production and Exports',
                     labels={'value': 'Growth Rate (%)', 'marketing_year': 'Marketing Year'},
                     template='plotly_white')
fig_growth.add_hline(y=0, line_dash="dash", line_color="black")
fig_growth.show()"""))

    # Distribution and Variability
    cells.append(nbf.v4.new_markdown_cell("## 8. Distribution of Key Metrics\nIdentifying the historical range and outliers in Sorghum data."))
    cells.append(nbf.v4.new_code_cell("""# Box plots for distribution
fig_box = px.box(df_annual.melt(id_vars=['marketing_year'], 
                                 value_vars=['production', 'exports', 'total_domestic_use']), 
                 x='variable', y='value', color='variable',
                 title='Distribution of Production, Exports, and Domestic Use',
                 labels={'value': 'Million Bushels', 'variable': 'Category'},
                 template='plotly_white')
fig_box.show()"""))

    # Correlation Analysis
    cells.append(nbf.v4.new_markdown_cell("## 9. Correlation Analysis"))
    cells.append(nbf.v4.new_code_cell("""# Select numeric columns for correlation
numeric_cols = ['beginning_stocks', 'production', 'imports', 'total_supply', 
                'feed_and_residual', 'food_seed_industrial', 'exports', 
                'total_domestic_use', 'total_use', 'ending_stocks']
corr = df_annual[numeric_cols].corr()

plt.figure(figsize=(12, 10))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Correlation Heatmap of Sorghum Market Indicators')
plt.show()"""))

    # Production vs Usage Scatter
    cells.append(nbf.v4.new_markdown_cell("## 10. Relationship: Production vs. Total Use"))
    cells.append(nbf.v4.new_code_cell("""# Scatter plot with trendline
fig_scatter = px.scatter(df_annual, x='production', y='total_use', 
                         trendline='ols',
                         title='Relationship between Annual Production and Total Utilization',
                         labels={'production': 'Production (Million Bushels)', 'total_use': 'Total Use (Million Bushels)'},
                         hover_data=['marketing_year'],
                         template='plotly_white')
fig_scatter.show()"""))

    # Final Interpretation
    cells.append(nbf.v4.new_markdown_cell("""## 11. Final Interpretation & Conclusion
Based on the enhanced analysis, we can draw more granular conclusions:
1. **Supply Volatility**: The stacked area chart reveals that production is the most volatile component of supply, while beginning stocks provide a moderate buffer.
2. **Export Sensitivity**: The growth rate analysis highlights that exports are highly volatile, often swinging more than production year-over-year.
3. **Strong Correlations**: There is a very high correlation between production and total use, suggesting that the US sorghum market is demand-driven and clears efficiently.
4. **Historical Shifts**: Significant shifts in usage patterns can be seen in the stacked bar chart, reflecting changing feed requirements and international trade policies.

---
*End of Analysis - Muhammad Usman, Scientific Officer*
"""))

    nb['cells'] = cells
    with open(output_path, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)

if __name__ == "__main__":
    create_notebook('e:/AI_Chilla/AI_CHILLA_2026/Kaggle_datasets/Sorghum/sorghum_analysis.ipynb')
