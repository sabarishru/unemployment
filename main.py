import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Professional style
sns.set_theme(style="whitegrid")


df1 = pd.read_csv("Unemployment in India.csv")

df1.columns = df1.columns.str.strip()
df1 = df1.dropna()

df1['Date'] = pd.to_datetime(df1['Date'])
df1 = df1.sort_values('Date')

# Monthly grouping for clean look
df1['Month'] = df1['Date'].dt.to_period('M')
monthly1 = df1.groupby('Month')['Estimated Unemployment Rate (%)'].mean().reset_index()
monthly1['Month'] = monthly1['Month'].dt.to_timestamp()

# Smooth data (optional but improves look)
monthly1['Smooth'] = monthly1['Estimated Unemployment Rate (%)'].rolling(window=3).mean()

plt.figure(figsize=(12,6))

plt.plot(monthly1['Month'], monthly1['Smooth'],
         linewidth=3)

plt.title("Overall Unemployment Trend in India", fontsize=16, fontweight='bold')
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")

plt.xticks(rotation=45)
plt.locator_params(axis='x', nbins=6)

plt.tight_layout()
plt.show()



df2 = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

df2.columns = df2.columns.str.strip()
df2 = df2.dropna()

df2['Date'] = pd.to_datetime(df2['Date'])
df2 = df2.sort_values('Date')

# Monthly grouping (VERY IMPORTANT for clean graph)
df2['Month'] = df2['Date'].dt.to_period('M')
monthly2 = df2.groupby('Month')['Estimated Unemployment Rate (%)'].mean().reset_index()
monthly2['Month'] = monthly2['Month'].dt.to_timestamp()

plt.figure(figsize=(12,6))

plt.plot(monthly2['Month'],
         monthly2['Estimated Unemployment Rate (%)'],
         linewidth=3)

plt.title("Unemployment Spike During COVID-19", fontsize=16, fontweight='bold')
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")

plt.xticks(rotation=45)
plt.locator_params(axis='x', nbins=6)

plt.tight_layout()
plt.show()