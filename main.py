import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
daily = pd.read_csv('worldometer_coronavirus_daily_data.csv')
summary = pd.read_csv('worldometer_coronavirus_summary_data.csv')

# ============================
# Data Cleaning
# ============================

# Convert 'date' column to datetime format
print("\nConverting date to datetime and check if any invalid date exists : ")
daily['date'] = pd.to_datetime(daily['date'], errors='coerce')
print(daily['date'].isna().sum())

# Check for duplicate (date, country) pairs
print("\nDuplicate [date,country] pair in dataset  : ")
dup_count = daily.duplicated(subset=["date", "country"]).sum()
print(dup_count)

# Recalculate daily new cases from cumulative totals
print("\nFilling blank daily_new_cases with current cumulative_total_cases - previous cumulative_total_cases ")
daily = daily.sort_values(['country', 'date'])
daily['daily_new_cases_recalc'] = daily.groupby('country')['cumulative_total_cases'].diff().fillna(0).clip(lower=0)
print(daily['daily_new_cases_recalc'].isna().sum(), daily['daily_new_cases_recalc'].min())

# Recalculate daily new deaths from cumulative totals
print("\nFilling blank daily_new_deaths with current cumulative_total_deaths - previous cumulative_total_deaths ")
daily['daily_new_deaths_recalc'] = daily.groupby('country')['cumulative_total_deaths'].diff().fillna(0).clip(lower=0)
print(daily['daily_new_deaths_recalc'].isna().sum(), daily['daily_new_deaths_recalc'].min())

# Print all unique country names
print(daily['country'].unique())

# Drop rows with missing total_deaths in summary dataset
summary = summary.dropna(subset=['total_deaths'])
print(summary['total_deaths'].isna().sum())
print(summary['total_recovered'].isna().sum())
print(summary['active_cases'].isna().sum())

# Convert columns to appropriate numeric types
print('\nConverting data_type of total_confirmed, total_deaths, total_tests')
summary['total_confirmed'] = summary['total_confirmed'].astype('int64')
summary['total_deaths'] = summary['total_deaths'].astype('int64')
summary['total_tests'] = summary['total_tests'].astype('Int64')  # Allows NaNs

# ============================
# Exploratory Data Analysis
# ============================

# Basic statistical summary
print(daily.describe())
print(summary.describe())

# ============================
# Time-Series Trends
# ============================

# Aggregate global daily new cases and deaths
global_daily = daily.groupby("date")[['daily_new_cases', 'daily_new_deaths']].sum().reset_index()

# Calculate 7-day rolling averages
global_daily['cases_7d_avg'] = global_daily['daily_new_cases'].rolling(7).mean()
global_daily['deaths_7d_avg'] = global_daily['daily_new_deaths'].rolling(7).mean()

# Plot global daily new cases
plt.figure(figsize=(12,6))
plt.plot(global_daily['date'], global_daily['daily_new_cases'], alpha=0.6, label="Daily New Cases")
plt.plot(global_daily['date'], global_daily['cases_7d_avg'], label="7-day avg", color="red")
plt.title("Global Daily New Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.legend()
plt.savefig("global_daily_new_cases.png")

# Plot global daily new deaths
plt.figure(figsize=(12,6))
plt.plot(global_daily['date'], global_daily['daily_new_deaths'], alpha=0.6, label="Daily New Deaths")
plt.plot(global_daily['date'], global_daily['deaths_7d_avg'], label="7-day avg", color="red")
plt.title("Global Daily New Deaths")
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.legend()
plt.savefig("global_daily_new_deaths.png")

# Country-specific trend: India
country = "India"
india_daily = daily[daily['country'] == country].copy()
india_daily['cases_7d_avg'] = india_daily['daily_new_cases'].rolling(7).mean()

plt.figure(figsize=(12,6))
plt.plot(india_daily['date'], india_daily['daily_new_cases'], alpha=0.6, label=f"{country} Daily New Cases")
plt.plot(india_daily['date'], india_daily['cases_7d_avg'], label="7-day avg", color="red")
plt.title("India Daily New Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.legend()
plt.savefig("india_daily_new_cases.png")

# ============================
# Top 10 Countries Analysis
# ============================

sns.set_theme(style="whitegrid")

# Top 10 countries by total confirmed cases
top_cases = summary.sort_values("total_confirmed", ascending=False).head(10)
plt.figure(figsize=(12,6))
sns.barplot(x="total_confirmed", y="country", data=top_cases, palette="Blues_r")
plt.title("Top 10 Countries by Total Confirmed Cases")
plt.xlabel("Total Confirmed Cases")
plt.ylabel("Country")
plt.savefig("top10_confirmed_cases.png")

# Top 10 countries by total deaths
top_deaths = summary.sort_values("total_deaths", ascending=False).head(10)
plt.figure(figsize=(12,6))
sns.barplot(x="total_deaths", y="country", data=top_deaths, palette="Reds_r")
plt.title("Top 10 Countries by Total Deaths")
plt.xlabel("Total Deaths")
plt.ylabel("Country")
plt.savefig("top10_deaths.png")

# Top 10 countries by cases per 1 million population
top_cases_per_1m = summary.sort_values("total_cases_per_1m_population", ascending=False).head(10)
plt.figure(figsize=(12,6))
sns.barplot(x="total_cases_per_1m_population", y="country", data=top_cases_per_1m, palette="Greens_r")
plt.title("Top 10 Countries by Cases per 1M Population")
plt.xlabel("Cases per 1M")
plt.ylabel("Country")
plt.savefig("top10_cases_per_million.png")

# ============================
# Correlation & Relationships
# ============================

# Heatmap of key indicators
corr_vars = [
    'total_confirmed',
    'total_deaths',
    'total_tests',
    'population',
    'total_cases_per_1m_population',
    'total_deaths_per_1m_population'
]
heatmap_data = summary[corr_vars].dropna()
corr_matrix = heatmap_data.corr()

plt.figure(figsize=(10,6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Correlation Heatmap: COVID-19 Indicators')
plt.savefig("covid_correlation_heatmap.png")

# Scatter plot: cases vs deaths per 1M (log scale)
plt.figure(figsize=(12,6))
sns.scatterplot(x='total_cases_per_1m_population', y='total_deaths_per_1m_population', data=summary, palette='gist_ncar')
plt.xscale("log")
plt.yscale("log")
plt.title("Cases vs Deaths per 1M (Log Scale)")
plt.savefig("scatter_cases_vs_deaths_per_million.png")

# Scatter plot: cases vs tests per 1M (log scale)
plt.figure(figsize=(12,6))
sns.scatterplot(x='total_cases_per_1m_population', y='total_tests_per_1m_population', data=summary, palette='gist_ncar')
plt.xscale("log")
plt.yscale("log")
plt.title("Cases vs Tests per 1M (Log Scale)")
plt.savefig("scatter_cases_vs_tests_per_million.png")

# ============================
# Global Cumulative Trends
# ============================

# Stacked area chart of global cumulative cases and deaths
global_cumulative = daily.groupby('date')[['cumulative_total_cases', 'cumulative_total_deaths']].sum().reset_index()
deaths_pct = global_cumulative["cumulative_total_deaths"] / global_cumulative["cumulative_total_cases"] * 100

plt.figure(figsize=(10,6))
plt.stackplot(global_cumulative['date'],
              global_cumulative['cumulative_total_cases'],
              global_cumulative['cumulative_total_deaths'],
              labels=['Total Cases', 'Total Deaths'])
plt.plot(global_cumulative["date"], deaths_pct, label="Death %", color="black")
plt.fill_between(global_cumulative["date"], global_cumulative["cumulative_total_cases"], color="skyblue", alpha=0.4)
plt.fill_between(global_cumulative["date"], global_cumulative["cumulative_total_deaths"], color="red", alpha=0.6)
plt.yscale("log")
plt.legend(loc='upper left')
plt.title("Global Cumulative COVID-19 Cases & Deaths")
plt.xlabel('Date')
plt.ylabel('Count (Log Scale)')
plt.savefig("global_cumulative_cases_deaths.png")