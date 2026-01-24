"""
Create a comprehensive Jupyter Notebook for Barley Dataset Analysis
Author: Muhammad Usman, Scientific Officer
"""

import nbformat as nbf

# Create a new notebook
nb = nbf.v4.new_notebook()

# List to store all cells
cells = []

# ============================================================================
# CELL 1: Title and Introduction (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""# 🌾 USDA Barley Supply & Disappearance Analysis
## Comprehensive Exploratory Data Analysis (1975-2026)

<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; border-radius: 15px; color: white; box-shadow: 0 10px 30px rgba(0,0,0,0.3);">
    <h2 style="color: white; margin-top: 0;">📊 Dataset Overview</h2>
    <p style="font-size: 16px; line-height: 1.6;">
        <strong>Author:</strong> Muhammad Usman, Scientific Officer<br>
        <strong>Dataset:</strong> USDA Barley Supply and Disappearance (51 Years)<br>
        <strong>Source:</strong> USDA Economic Research Service<br>
        <strong>Time Period:</strong> 1975/76 - 2025/26<br>
        <strong>Records:</strong> 51 Annual Observations
    </p>
</div>

---

### 🎯 Analysis Objectives

This notebook provides a **comprehensive exploratory data analysis (EDA)** of U.S. barley supply and disappearance data spanning 51 marketing years.

**Key Analysis Areas:**
- 📈 Descriptive statistics and data quality assessment
- 📊 Long-term production and consumption trends
- ⚖️ Supply and demand dynamics
- 🌍 Trade pattern evolution (imports/exports)
- 📦 Inventory management insights
- 🎨 Interactive visualizations with Plotly

**Perfect for:** Data science students, agricultural economists, market analysts, and anyone interested in understanding U.S. barley market dynamics.

---"""))

# ============================================================================
# CELL 2: Import Libraries (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Import required libraries
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio
import warnings

# Configure settings
warnings.filterwarnings('ignore')
pio.templates.default = "plotly_white"
pd.set_option('display.max_columns', None)
pd.set_option('display.precision', 2)

print("✓ Libraries imported successfully!")
print(f"✓ Pandas version: {pd.__version__}")
print(f"✓ NumPy version: {np.__version__}")"""))

# ============================================================================
# CELL 3: Data Loading (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 1️⃣ Data Loading & Initial Exploration

Let's load the refined barley dataset and perform initial exploration to understand its structure and content."""))

# ============================================================================
# CELL 4: Load Data (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Load the refined barley dataset
df = pd.read_csv('barley_refined.csv')

print("="*70)
print("DATASET LOADED SUCCESSFULLY")
print("="*70)
print(f"\\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Time Period: {df['Marketing_Year'].iloc[0]} to {df['Marketing_Year'].iloc[-1]}")
print(f"\\nColumn Names:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:2d}. {col}")"""))

# ============================================================================
# CELL 5: Display First Rows (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Display first 10 rows
print("\\n" + "="*70)
print("FIRST 10 RECORDS")
print("="*70)
df.head(10)"""))

# ============================================================================
# CELL 6: Data Info (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Dataset information
print("="*70)
print("DATASET INFORMATION")
print("="*70)
df.info()

print("\\n" + "="*70)
print("MISSING VALUES CHECK")
print("="*70)
missing = df.isnull().sum()
print(missing)
print(f"\\n✓ Total Missing Values: {missing.sum()}")"""))

# ============================================================================
# CELL 7: Descriptive Statistics Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 2️⃣ Descriptive Statistics

Let's examine the statistical properties of our dataset to understand the central tendencies, dispersion, and distribution of barley supply and demand metrics."""))

# ============================================================================
# CELL 8: Summary Statistics (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Generate comprehensive summary statistics
print("="*70)
print("SUMMARY STATISTICS (All values in Million Bushels)")
print("="*70)

# Select numeric columns only
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Display summary statistics
summary = df[numeric_cols].describe()
print(summary.to_string())

# Additional statistics
print("\\n" + "="*70)
print("ADDITIONAL STATISTICS")
print("="*70)
print(f"Coefficient of Variation (Production): {(df['Production'].std() / df['Production'].mean() * 100):.2f}%")
print(f"Coefficient of Variation (Exports): {(df['Exports'].std() / df['Exports'].mean() * 100):.2f}%")
print(f"\\nProduction Range: {df['Production'].min():.2f} to {df['Production'].max():.2f} million bushels")
print(f"Production Volatility: {df['Production'].max() - df['Production'].min():.2f} million bushels")"""))

# ============================================================================
# CELL 9: Key Metrics (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Calculate key metrics
print("="*70)
print("KEY MARKET METRICS")
print("="*70)

# Calculate derived metrics
df['Net_Exports'] = df['Exports'] - df['Imports']
df['Self_Sufficiency_Ratio'] = (df['Production'] / df['Total_Domestic_Use']) * 100
df['Stock_to_Use_Ratio'] = (df['Ending_Stocks'] / df['Total_Use']) * 100
df['Import_Dependency'] = (df['Imports'] / df['Total_Supply']) * 100

print(f"\\nAverage Net Exports: {df['Net_Exports'].mean():.2f} million bushels")
print(f"Average Self-Sufficiency Ratio: {df['Self_Sufficiency_Ratio'].mean():.2f}%")
print(f"Average Stock-to-Use Ratio: {df['Stock_to_Use_Ratio'].mean():.2f}%")
print(f"Average Import Dependency: {df['Import_Dependency'].mean():.2f}%")

# Display recent years
print("\\n" + "="*70)
print("RECENT YEARS SNAPSHOT (Last 5 Years)")
print("="*70)
print(df[['Marketing_Year', 'Production', 'Total_Domestic_Use', 'Exports', 'Ending_Stocks']].tail())"""))

# ============================================================================
# CELL 10: Time Series Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 3️⃣ Time Series Analysis

### 📈 Production Trends Over Time

Let's visualize how barley production has evolved over the past 51 years."""))

# ============================================================================
# CELL 11: Production Trend Visualization (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create interactive production trend chart
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Production'],
    mode='lines+markers',
    name='Production',
    line=dict(color='#2E7D32', width=3),
    marker=dict(size=6, color='#4CAF50'),
    fill='tozeroy',
    fillcolor='rgba(76, 175, 80, 0.1)',
    hovertemplate='<b>Year:</b> %{x}<br><b>Production:</b> %{y:.2f} million bushels<extra></extra>'
))

# Add trend line
z = np.polyfit(range(len(df)), df['Production'], 1)
p = np.poly1d(z)
fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=p(range(len(df))),
    mode='lines',
    name='Trend Line',
    line=dict(color='red', width=2, dash='dash'),
    hovertemplate='<b>Trend:</b> %{y:.2f}<extra></extra>'
))

fig.update_layout(
    title={
        'text': '🌾 U.S. Barley Production Over Time (1975-2026)',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    xaxis_title='Marketing Year',
    yaxis_title='Production (Million Bushels)',
    hovermode='x unified',
    height=500,
    template='plotly_white',
    showlegend=True,
    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
)

# Update x-axis to show every 5th year
fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5)

fig.show()

# Calculate trend
slope = z[0]
print(f"\\n📊 Production Trend: {slope:.2f} million bushels per year ({'increasing' if slope > 0 else 'decreasing'})")"""))

# ============================================================================
# CELL 12: Supply Components Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

### 📦 Supply Components Analysis

Understanding the composition of barley supply: Beginning Stocks, Production, and Imports."""))

# ============================================================================
# CELL 13: Supply Components Stacked Area (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create stacked area chart for supply components
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Beginning_Stocks'],
    name='Beginning Stocks',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(255, 152, 0, 0.6)',
    line=dict(width=0.5, color='rgba(255, 152, 0, 1)'),
    hovertemplate='<b>Beginning Stocks:</b> %{y:.2f}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Production'],
    name='Production',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(76, 175, 80, 0.6)',
    line=dict(width=0.5, color='rgba(76, 175, 80, 1)'),
    hovertemplate='<b>Production:</b> %{y:.2f}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Imports'],
    name='Imports',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(33, 150, 243, 0.6)',
    line=dict(width=0.5, color='rgba(33, 150, 243, 1)'),
    hovertemplate='<b>Imports:</b> %{y:.2f}<extra></extra>'
))

fig.update_layout(
    title={
        'text': '📦 Barley Supply Components Over Time',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    xaxis_title='Marketing Year',
    yaxis_title='Million Bushels',
    hovermode='x unified',
    height=500,
    template='plotly_white',
    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
)

fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5)

fig.show()

print("\\n📊 Supply Component Averages:")
print(f"  • Beginning Stocks: {df['Beginning_Stocks'].mean():.2f} million bushels ({df['Beginning_Stocks'].mean()/df['Total_Supply'].mean()*100:.1f}% of total supply)")
print(f"  • Production: {df['Production'].mean():.2f} million bushels ({df['Production'].mean()/df['Total_Supply'].mean()*100:.1f}% of total supply)")
print(f"  • Imports: {df['Imports'].mean():.2f} million bushels ({df['Imports'].mean()/df['Total_Supply'].mean()*100:.1f}% of total supply)")"""))

# ============================================================================
# CELL 14: Demand Components Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

### 🎯 Demand Components Analysis

Analyzing how barley is used: Food/Alcohol/Industrial, Seed Use, Feed & Residual, and Exports."""))

# ============================================================================
# CELL 15: Demand Components Stacked Area (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create stacked area chart for demand components
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Food_Alcohol_Industrial'],
    name='Food/Alcohol/Industrial',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(156, 39, 176, 0.6)',
    line=dict(width=0.5, color='rgba(156, 39, 176, 1)'),
    hovertemplate='<b>Food/Alcohol/Industrial:</b> %{y:.2f}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Seed_Use'],
    name='Seed Use',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(139, 195, 74, 0.6)',
    line=dict(width=0.5, color='rgba(139, 195, 74, 1)'),
    hovertemplate='<b>Seed Use:</b> %{y:.2f}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Feed_Residual'],
    name='Feed & Residual',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(255, 193, 7, 0.6)',
    line=dict(width=0.5, color='rgba(255, 193, 7, 1)'),
    hovertemplate='<b>Feed & Residual:</b> %{y:.2f}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=df['Marketing_Year'],
    y=df['Exports'],
    name='Exports',
    mode='lines',
    stackgroup='one',
    fillcolor='rgba(244, 67, 54, 0.6)',
    line=dict(width=0.5, color='rgba(244, 67, 54, 1)'),
    hovertemplate='<b>Exports:</b> %{y:.2f}<extra></extra>'
))

fig.update_layout(
    title={
        'text': '🎯 Barley Demand Components Over Time',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    xaxis_title='Marketing Year',
    yaxis_title='Million Bushels',
    hovermode='x unified',
    height=500,
    template='plotly_white',
    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
)

fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5)

fig.show()

print("\\n📊 Demand Component Averages:")
print(f"  • Food/Alcohol/Industrial: {df['Food_Alcohol_Industrial'].mean():.2f} million bushels ({df['Food_Alcohol_Industrial'].mean()/df['Total_Use'].mean()*100:.1f}% of total use)")
print(f"  • Seed Use: {df['Seed_Use'].mean():.2f} million bushels ({df['Seed_Use'].mean()/df['Total_Use'].mean()*100:.1f}% of total use)")
print(f"  • Feed & Residual: {df['Feed_Residual'].mean():.2f} million bushels ({df['Feed_Residual'].mean()/df['Total_Use'].mean()*100:.1f}% of total use)")
print(f"  • Exports: {df['Exports'].mean():.2f} million bushels ({df['Exports'].mean()/df['Total_Use'].mean()*100:.1f}% of total use)")"""))

# ============================================================================
# CELL 16: Trade Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

### 🌍 International Trade Analysis

Examining barley import and export patterns to understand U.S. position in global markets."""))

# ============================================================================
# CELL 17: Trade Balance Visualization (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create trade balance visualization
fig = make_subplots(
    rows=2, cols=1,
    subplot_titles=('Imports vs Exports Over Time', 'Net Export Position'),
    vertical_spacing=0.15,
    specs=[[{"secondary_y": False}], [{"secondary_y": False}]]
)

# Top chart: Imports vs Exports
fig.add_trace(
    go.Scatter(x=df['Marketing_Year'], y=df['Imports'], name='Imports',
               mode='lines+markers', line=dict(color='#2196F3', width=3),
               marker=dict(size=5), hovertemplate='<b>Imports:</b> %{y:.2f}<extra></extra>'),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(x=df['Marketing_Year'], y=df['Exports'], name='Exports',
               mode='lines+markers', line=dict(color='#F44336', width=3),
               marker=dict(size=5), hovertemplate='<b>Exports:</b> %{y:.2f}<extra></extra>'),
    row=1, col=1
)

# Bottom chart: Net Exports
colors = ['green' if x > 0 else 'red' for x in df['Net_Exports']]
fig.add_trace(
    go.Bar(x=df['Marketing_Year'], y=df['Net_Exports'], name='Net Exports',
           marker_color=colors, hovertemplate='<b>Net Exports:</b> %{y:.2f}<extra></extra>'),
    row=2, col=1
)

fig.update_layout(
    title={
        'text': '🌍 U.S. Barley International Trade Analysis',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    height=800,
    showlegend=True,
    hovermode='x unified',
    template='plotly_white'
)

fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5, row=1, col=1)
fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5, row=2, col=1)
fig.update_yaxes(title_text='Million Bushels', row=1, col=1)
fig.update_yaxes(title_text='Million Bushels', row=2, col=1)

fig.show()

# Trade statistics
print("\\n📊 Trade Statistics:")
print(f"  • Average Imports: {df['Imports'].mean():.2f} million bushels")
print(f"  • Average Exports: {df['Exports'].mean():.2f} million bushels")
print(f"  • Average Net Exports: {df['Net_Exports'].mean():.2f} million bushels")
print(f"  • Years as Net Exporter: {(df['Net_Exports'] > 0).sum()} out of {len(df)}")
print(f"  • Years as Net Importer: {(df['Net_Exports'] < 0).sum()} out of {len(df)}")"""))

# ============================================================================
# CELL 18: Stock Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

### 📊 Inventory Management Analysis

Analyzing stock levels and the stock-to-use ratio to understand market stability and buffer capacity."""))

# ============================================================================
# CELL 19: Stock Levels Visualization (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create stock analysis visualization
fig = make_subplots(
    rows=2, cols=1,
    subplot_titles=('Beginning vs Ending Stocks', 'Stock-to-Use Ratio (%)'),
    vertical_spacing=0.15
)

# Top chart: Beginning vs Ending Stocks
fig.add_trace(
    go.Scatter(x=df['Marketing_Year'], y=df['Beginning_Stocks'], name='Beginning Stocks',
               mode='lines', line=dict(color='#FF9800', width=2),
               fill='tonexty', hovertemplate='<b>Beginning:</b> %{y:.2f}<extra></extra>'),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(x=df['Marketing_Year'], y=df['Ending_Stocks'], name='Ending Stocks',
               mode='lines', line=dict(color='#9C27B0', width=2),
               fill='tozeroy', fillcolor='rgba(156, 39, 176, 0.2)',
               hovertemplate='<b>Ending:</b> %{y:.2f}<extra></extra>'),
    row=1, col=1
)

# Bottom chart: Stock-to-Use Ratio
fig.add_trace(
    go.Scatter(x=df['Marketing_Year'], y=df['Stock_to_Use_Ratio'], name='Stock-to-Use Ratio',
               mode='lines+markers', line=dict(color='#00BCD4', width=3),
               marker=dict(size=5), fill='tozeroy', fillcolor='rgba(0, 188, 212, 0.1)',
               hovertemplate='<b>Ratio:</b> %{y:.2f}%<extra></extra>'),
    row=2, col=1
)

# Add average line
avg_ratio = df['Stock_to_Use_Ratio'].mean()
fig.add_hline(y=avg_ratio, line_dash='dash', line_color='red',
              annotation_text=f'Average: {avg_ratio:.1f}%',
              annotation_position='right', row=2, col=1)

fig.update_layout(
    title={
        'text': '📦 Barley Inventory Management Analysis',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    height=800,
    showlegend=True,
    hovermode='x unified',
    template='plotly_white'
)

fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5, row=1, col=1)
fig.update_xaxes(tickangle=-45, tickmode='linear', dtick=5, row=2, col=1)
fig.update_yaxes(title_text='Million Bushels', row=1, col=1)
fig.update_yaxes(title_text='Percentage (%)', row=2, col=1)

fig.show()

print("\\n📊 Stock Management Metrics:")
print(f"  • Average Beginning Stocks: {df['Beginning_Stocks'].mean():.2f} million bushels")
print(f"  • Average Ending Stocks: {df['Ending_Stocks'].mean():.2f} million bushels")
print(f"  • Average Stock-to-Use Ratio: {df['Stock_to_Use_Ratio'].mean():.2f}%")
print(f"  • Highest Stock-to-Use Ratio: {df['Stock_to_Use_Ratio'].max():.2f}% ({df.loc[df['Stock_to_Use_Ratio'].idxmax(), 'Marketing_Year']})")
print(f"  • Lowest Stock-to-Use Ratio: {df['Stock_to_Use_Ratio'].min():.2f}% ({df.loc[df['Stock_to_Use_Ratio'].idxmin(), 'Marketing_Year']})")"""))

# ============================================================================
# CELL 20: Correlation Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 4️⃣ Correlation Analysis

### 🔗 Relationships Between Variables

Understanding how different supply and demand factors relate to each other."""))

# ============================================================================
# CELL 21: Correlation Heatmap (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Calculate correlation matrix
correlation_cols = ['Production', 'Imports', 'Exports', 'Total_Supply', 
                    'Food_Alcohol_Industrial', 'Seed_Use', 'Feed_Residual',
                    'Total_Domestic_Use', 'Ending_Stocks']

corr_matrix = df[correlation_cols].corr()

# Create interactive heatmap
fig = go.Figure(data=go.Heatmap(
    z=corr_matrix.values,
    x=corr_matrix.columns,
    y=corr_matrix.columns,
    colorscale='RdBu',
    zmid=0,
    text=corr_matrix.values.round(2),
    texttemplate='%{text}',
    textfont={"size": 10},
    colorbar=dict(title="Correlation"),
    hovertemplate='<b>%{x}</b> vs <b>%{y}</b><br>Correlation: %{z:.3f}<extra></extra>'
))

fig.update_layout(
    title={
        'text': '🔗 Correlation Matrix: Barley Supply & Demand Factors',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    xaxis_title='',
    yaxis_title='',
    height=700,
    width=900,
    template='plotly_white'
)

fig.update_xaxes(tickangle=-45)

fig.show()

# Find strongest correlations
print("\\n📊 Strongest Positive Correlations:")
corr_pairs = []
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        corr_pairs.append((corr_matrix.columns[i], corr_matrix.columns[j], corr_matrix.iloc[i, j]))

corr_pairs_sorted = sorted(corr_pairs, key=lambda x: abs(x[2]), reverse=True)
for var1, var2, corr in corr_pairs_sorted[:5]:
    print(f"  • {var1} ↔ {var2}: {corr:.3f}")"""))

# ============================================================================
# CELL 22: Distribution Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 5️⃣ Distribution Analysis

### 📊 Understanding Data Distributions

Analyzing the distribution of key variables using box plots and histograms."""))

# ============================================================================
# CELL 23: Box Plots (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create box plots for key variables
variables = ['Production', 'Total_Domestic_Use', 'Exports', 'Ending_Stocks']

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=variables,
    vertical_spacing=0.12,
    horizontal_spacing=0.1
)

colors = ['#4CAF50', '#2196F3', '#F44336', '#9C27B0']

for idx, (var, color) in enumerate(zip(variables, colors)):
    row = idx // 2 + 1
    col = idx % 2 + 1
    
    fig.add_trace(
        go.Box(y=df[var], name=var, marker_color=color,
               boxmean='sd', hovertemplate='<b>%{y:.2f}</b> million bushels<extra></extra>'),
        row=row, col=col
    )

fig.update_layout(
    title={
        'text': '📊 Distribution of Key Barley Metrics',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    height=700,
    showlegend=False,
    template='plotly_white'
)

for i in range(1, 5):
    row = (i-1) // 2 + 1
    col = (i-1) % 2 + 1
    fig.update_yaxes(title_text='Million Bushels', row=row, col=col)

fig.show()

# Print distribution statistics
print("\\n📊 Distribution Statistics:")
for var in variables:
    print(f"\\n{var}:")
    print(f"  • Mean: {df[var].mean():.2f}")
    print(f"  • Median: {df[var].median():.2f}")
    print(f"  • Std Dev: {df[var].std():.2f}")
    print(f"  • Skewness: {df[var].skew():.3f}")"""))

# ============================================================================
# CELL 24: Comparative Analysis Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 6️⃣ Comparative Analysis

### 📈 Decade-by-Decade Comparison

Comparing barley metrics across different decades to identify long-term trends."""))

# ============================================================================
# CELL 25: Decade Comparison (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Create decade column
def assign_decade(year_str):
    year = int(year_str.split('/')[0])
    if year < 1980:
        return '1975-1979'
    elif year < 1990:
        return '1980-1989'
    elif year < 2000:
        return '1990-1999'
    elif year < 2010:
        return '2000-2009'
    elif year < 2020:
        return '2010-2019'
    else:
        return '2020-2026'

df['Decade'] = df['Marketing_Year'].apply(assign_decade)

# Calculate decade averages
decade_stats = df.groupby('Decade')[['Production', 'Total_Domestic_Use', 'Exports', 'Imports']].mean().round(2)

# Create grouped bar chart
fig = go.Figure()

metrics = ['Production', 'Total_Domestic_Use', 'Exports', 'Imports']
colors = ['#4CAF50', '#2196F3', '#F44336', '#FF9800']

for metric, color in zip(metrics, colors):
    fig.add_trace(go.Bar(
        x=decade_stats.index,
        y=decade_stats[metric],
        name=metric,
        marker_color=color,
        text=decade_stats[metric].round(1),
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>%{y:.2f} million bushels<extra></extra>'
    ))

fig.update_layout(
    title={
        'text': '📊 Barley Metrics by Decade',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Arial Black'}
    },
    xaxis_title='Decade',
    yaxis_title='Million Bushels',
    barmode='group',
    height=600,
    template='plotly_white',
    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
)

fig.show()

print("\\n📊 Decade-by-Decade Averages (Million Bushels):")
print(decade_stats.to_string())"""))

# ============================================================================
# CELL 26: Key Insights Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 7️⃣ Key Insights & Interpretations

### 🎯 Major Findings from the Analysis

Based on our comprehensive EDA, here are the key insights about U.S. barley supply and disappearance over the past 51 years:"""))

# ============================================================================
# CELL 27: Key Insights (Code)
# ============================================================================
cells.append(nbf.v4.new_code_cell("""# Generate automated insights
print("="*70)
print("KEY INSIGHTS FROM BARLEY SUPPLY & DISAPPEARANCE ANALYSIS")
print("="*70)

# 1. Production Trends
prod_change = ((df['Production'].iloc[-5:].mean() - df['Production'].iloc[:5].mean()) / df['Production'].iloc[:5].mean()) * 100
print(f"\\n1️⃣ PRODUCTION TRENDS:")
print(f"   • Production has {'increased' if prod_change > 0 else 'decreased'} by {abs(prod_change):.1f}% comparing")
print(f"     the first 5 years to the last 5 years of the dataset")
print(f"   • Highest production: {df['Production'].max():.2f} million bushels ({df.loc[df['Production'].idxmax(), 'Marketing_Year']})")
print(f"   • Lowest production: {df['Production'].min():.2f} million bushels ({df.loc[df['Production'].idxmin(), 'Marketing_Year']})")
print(f"   • Coefficient of variation: {(df['Production'].std()/df['Production'].mean()*100):.1f}% (indicates {'high' if (df['Production'].std()/df['Production'].mean()*100) > 30 else 'moderate'} volatility)")

# 2. Trade Patterns
print(f"\\n2️⃣ INTERNATIONAL TRADE:")
print(f"   • U.S. is a net {'exporter' if df['Net_Exports'].mean() > 0 else 'importer'} on average")
print(f"   • Average net exports: {df['Net_Exports'].mean():.2f} million bushels")
print(f"   • Export volatility: {(df['Exports'].std()/df['Exports'].mean()*100):.1f}% coefficient of variation")
print(f"   • Peak export year: {df.loc[df['Exports'].idxmax(), 'Marketing_Year']} ({df['Exports'].max():.2f} million bushels)")

# 3. Consumption Patterns
feed_pct = (df['Feed_Residual'].mean() / df['Total_Domestic_Use'].mean()) * 100
food_pct = (df['Food_Alcohol_Industrial'].mean() / df['Total_Domestic_Use'].mean()) * 100
print(f"\\n3️⃣ DOMESTIC CONSUMPTION:")
print(f"   • Feed & Residual is the dominant use at {feed_pct:.1f}% of domestic consumption")
print(f"   • Food/Alcohol/Industrial represents {food_pct:.1f}% of domestic use")
print(f"   • Seed use accounts for {(df['Seed_Use'].mean()/df['Total_Domestic_Use'].mean()*100):.1f}% of domestic use")

# 4. Stock Management
print(f"\\n4️⃣ INVENTORY MANAGEMENT:")
print(f"   • Average stock-to-use ratio: {df['Stock_to_Use_Ratio'].mean():.1f}%")
print(f"   • This indicates {'comfortable' if df['Stock_to_Use_Ratio'].mean() > 30 else 'tight'} supply buffers")
print(f"   • Ending stocks range from {df['Ending_Stocks'].min():.2f} to {df['Ending_Stocks'].max():.2f} million bushels")

# 5. Self-Sufficiency
print(f"\\n5️⃣ SELF-SUFFICIENCY:")
print(f"   • Average self-sufficiency ratio: {df['Self_Sufficiency_Ratio'].mean():.1f}%")
print(f"   • U.S. produces {'more than' if df['Self_Sufficiency_Ratio'].mean() > 100 else 'less than'} it consumes domestically")
print(f"   • Import dependency: {df['Import_Dependency'].mean():.2f}% of total supply")

print("\\n" + "="*70)"""))

# ============================================================================
# CELL 28: Conclusion Header (Markdown)
# ============================================================================
cells.append(nbf.v4.new_markdown_cell("""---

## 8️⃣ Conclusions & Further Analysis

### 📝 Summary

This comprehensive analysis of 51 years of USDA barley supply and disappearance data reveals:

1. **Production Volatility**: Barley production shows significant year-to-year variation, influenced by weather, market conditions, and policy factors.

2. **Trade Dynamics**: The U.S. position in global barley trade has evolved considerably, with export levels showing high variability.

3. **Consumption Patterns**: Feed and residual use dominates domestic consumption, reflecting barley's primary role in livestock production.

4. **Market Stability**: Stock-to-use ratios provide insights into market buffer capacity and potential price volatility.

5. **Long-term Trends**: Decade-by-decade analysis reveals structural changes in U.S. barley agriculture and markets.

### 🚀 Suggestions for Further Analysis

**For Beginners:**
- Forecast future production using simple moving averages
- Analyze the relationship between production and exports
- Create regional breakdowns if data is available
- Study the impact of specific policy changes

**Advanced Analysis:**
- Time series forecasting with ARIMA or Prophet models
- Machine learning models to predict production based on various factors
- Econometric analysis of price relationships (if price data is added)
- Comparative analysis with other grain commodities
- Climate impact analysis on production volatility

### 📚 Learning Resources

- **USDA ERS**: https://www.ers.usda.gov/
- **Time Series Analysis**: Forecasting: Principles and Practice (Hyndman & Athanasopoulos)
- **Agricultural Economics**: USDA Agricultural Projections reports
- **Data Visualization**: Plotly documentation and examples

---

### 👨‍🔬 About This Analysis

**Author**: Muhammad Usman, Scientific Officer  
**Dataset**: USDA Barley Supply and Disappearance (1975-2026)  
**Source**: USDA Economic Research Service  
**Tools**: Python, Pandas, Plotly  
**Date**: January 2026

---

<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
    <h3 style="color: white; margin-top: 0;">Thank you for exploring this analysis!</h3>
    <p>If you found this notebook helpful, please upvote and share your feedback.</p>
    <p>For questions or collaborations, feel free to reach out!</p>
</div>"""))

# ============================================================================
# Save the notebook
# ============================================================================
nb['cells'] = cells

# Write to file
with open('barley_analysis.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("[OK] Jupyter Notebook created successfully: barley_analysis.ipynb")
print(f"[OK] Total cells: {len(cells)}")
print("[OK] Ready for Kaggle upload!")
