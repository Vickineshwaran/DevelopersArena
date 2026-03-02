import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats
import statsmodels.api as sm

# =============================
# LOAD DATASETS
# =============================
sales = pd.read_csv("sales_data.csv")
churn = pd.read_csv("customer_churn.csv")

# =============================
# DESCRIPTIVE STATISTICS
# =============================
mean_sales = sales['Total_Sales'].mean()
median_sales = sales['Total_Sales'].median()
std_sales = sales['Total_Sales'].std()

print("Average Sales:", mean_sales)
print("Median Sales:", median_sales)
print("Std Dev:", std_sales)

# =============================
# DISTRIBUTION ANALYSIS
# =============================
sns.histplot(sales['Total_Sales'], kde=True)
plt.title("Distribution of Total Sales")
plt.show()

# =============================
# CORRELATION ANALYSIS
# =============================
corr = sales[['Quantity', 'Price', 'Total_Sales']].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Sales Correlation Heatmap")
plt.show()

# =============================
# HYPOTHESIS TESTING (t-test)
# =============================
churn_yes = churn[churn['Churn'] == 1]['MonthlyCharges']
churn_no = churn[churn['Churn'] == 0]['MonthlyCharges']

t_stat, p_value = stats.ttest_ind(churn_yes, churn_no)
print("T-test p-value (MonthlyCharges vs Churn):", p_value)

# =============================
# ANOVA TEST
# =============================
groups = [
    churn[churn['Contract'] == c]['MonthlyCharges']
    for c in churn['Contract'].unique()
]
anova_stat, anova_p = stats.f_oneway(*groups)
print("ANOVA p-value (Contract vs MonthlyCharges):", anova_p)

# =============================
# CONFIDENCE INTERVAL
# =============================
confidence = 0.95
mean = mean_sales
sem = stats.sem(sales['Total_Sales'])
ci = stats.t.interval(confidence, len(sales)-1, mean, sem)
print("95% Confidence Interval:", ci)

# =============================
# REGRESSION ANALYSIS
# =============================
X = sales[['Quantity', 'Price']]
y = sales['Total_Sales']
X = sm.add_constant(X)

model = sm.OLS(y, X).fit()
print(model.summary())