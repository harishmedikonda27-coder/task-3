import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================

# Load dataset
df = pd.read_csv("D:/Retail_project/nvida_stock_prices.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# ==========================================
# 1. DATA UNDERSTANDING
# ==========================================

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

# ==========================================
# 2. BASIC DATA CHECK
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())

df = df.dropna()

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Extract year
df['Year'] = df['Date'].dt.year

# ==========================================
# 3. STATISTICAL ANALYSIS
# ==========================================

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Closing Price:")
print(round(df['Close'].mean(), 2))

print("\nHighest Stock Price:")
print(df['High'].max())

print("\nLowest Stock Price:")
print(df['Low'].min())

# ==========================================
# 4. CORRELATION ANALYSIS
# ==========================================

correlation = df[
    ['Open', 'High', 'Low',
     'Close', 'Volume']
].corr()

print("\nCorrelation Matrix:")
print(correlation)

# ==========================================
# 5. VISUALIZATION
# ==========================================

# Closing Price Trend
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Close'])

plt.title("NVIDIA Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Close Price")

plt.xticks(rotation=45)
plt.grid(True)

plt.show()

# Trading Volume Trend
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Volume'])

plt.title("Trading Volume Over Time")
plt.xlabel("Date")
plt.ylabel("Volume")

plt.xticks(rotation=45)
plt.grid(True)

plt.show()

# Open vs Close
plt.figure(figsize=(8,5))
plt.scatter(
    df['Open'],
    df['Close']
)

plt.title("Open Price vs Close Price")
plt.xlabel("Open Price")
plt.ylabel("Close Price")

plt.grid(True)

plt.show()

# High vs Low
plt.figure(figsize=(8,5))
plt.scatter(
    df['High'],
    df['Low']
)

plt.title("High Price vs Low Price")
plt.xlabel("High Price")
plt.ylabel("Low Price")

plt.grid(True)

plt.show()

# Year-wise Average Closing Price
yearly_close = (
    df.groupby('Year')['Close']
    .mean()
)

plt.figure(figsize=(10,5))

plt.bar(
    yearly_close.index,
    yearly_close.values
)

plt.title("Year-wise Average Closing Price")
plt.xlabel("Year")
plt.ylabel("Average Close Price")

plt.show()

# ==========================================
# 6. INSIGHTS
# ==========================================

print("\nInsights:")

print(
    "1. NVIDIA stock prices fluctuate over time."
)

print(
    "2. Trading volume changes across dates."
)

print(
    "3. Open and Close prices show strong relationship."
)

print(
    "4. High and Low prices indicate market volatility."
)

print(
    "5. Year-wise trends help understand stock growth."
)

# ==========================================
# 7. CONCLUSION
# ==========================================

print("\nConclusion:")

print(
    "EDA was performed on NVIDIA stock data "
    "to explore trends, relationships, "
    "and stock market behavior."
)