import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Load dataset
df = pd.read_csv("sales_data.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Seaborn theme
sns.set_theme(style="whitegrid")

# --------------------------------
# 1. BOX PLOT – Sales Distribution
# --------------------------------
plt.figure(figsize=(7,4))
sns.boxplot(x="Product", y="Total_Sales", data=df)
plt.title("Total Sales Distribution by Product")
plt.xticks(rotation=30)
plt.show()

# --------------------------------
# 2. VIOLIN PLOT – Sales Spread
# --------------------------------
plt.figure(figsize=(7,4))
sns.violinplot(x="Region", y="Total_Sales", data=df)
plt.title("Total Sales Spread by Region")
plt.show()

# --------------------------------
# 3. HEATMAP – Correlation
# --------------------------------
corr = df[['Quantity', 'Price', 'Total_Sales']].corr()

plt.figure(figsize=(5,4))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# --------------------------------
# 4. INTERACTIVE LINE CHART
# --------------------------------
fig = px.line(
    df,
    x="Date",
    y="Total_Sales",
    color="Region",
    title="Interactive Sales Trend by Region"
)
fig.show()

# --------------------------------
# 5. INTERACTIVE BAR CHART
# --------------------------------
fig2 = px.bar(
    df,
    x="Product",
    y="Total_Sales",
    color="Region",
    title="Product Performance by Region"
)
fig2.show()