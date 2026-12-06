import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("supply_chain.csv")


print(df.head())

print("Dataset Shape:", df.shape)

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])

print("Column Names:")
print(df.columns)

df.info()

print(df.describe())

print(df.describe(include='object'))

# Check missing values in each column
print(df.isnull().sum())

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("Missing Value Percentage:")
print(missing_percentage)

missing_data = df.isnull().sum()

print(missing_data[missing_data > 0])

df = df.dropna()

df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Region'] = df['Region'].fillna('Unknown')

print("Missing values after cleaning:")
print(df.isnull().sum())

print(df.isnull().sum())

print("Total Duplicate Rows:", df.duplicated().sum())

duplicates = df[df.duplicated()]
print("Duplicate Records:")
print(duplicates)

df = df.drop_duplicates()

print("Dataset Shape After Removing Duplicates:", df.shape)

print("Duplicates After Cleaning:", df.duplicated().sum())

# Check negative values

print("Negative Units Sold:")
print(df[df['Units_Sold'] < 0])

print("Negative Inventory:")
print(df[df['Inventory_Level'] < 0])

print("Negative Unit Cost:")
print(df[df['Unit_Cost'] < 0])

print("Negative Unit Price:")
print(df[df['Unit_Price'] < 0])

print("Negative Units Sold:", (df['Units_Sold'] < 0).sum())

print("Negative Inventory:", (df['Inventory_Level'] < 0).sum())

print("Negative Unit Cost:", (df['Unit_Cost'] < 0).sum())

print("Negative Unit Price:", (df['Unit_Price'] < 0).sum())

df = df[
    (df['Units_Sold'] >= 0) &
    (df['Inventory_Level'] >= 0) &
    (df['Unit_Cost'] >= 0) &
    (df['Unit_Price'] >= 0)
]

print("Zero Units Sold:",
      (df['Units_Sold'] == 0).sum())

print("Zero Inventory:",
      (df['Inventory_Level'] == 0).sum())

print("Zero Unit Cost:",
      (df['Unit_Cost'] == 0).sum())

#Pandas
print(df.columns.tolist())

print(df['Date'].dtype)

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

print(df['Date'].dtype)

print(df['Date'].head())

print("Invalid Dates:", df['Date'].isnull().sum())

# Create new columns for Year, Month, and Day from the 'Date' column
df['Year'] = df['Date'].dt.year

df['Month'] = df['Date'].dt.month

df['Day'] = df['Date'].dt.day

df['Month_Name'] = df['Date'].dt.month_name()

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

print(df['Date'].dtype)
print(df['Date'].head())
print("Invalid Dates:", df['Date'].isnull().sum())

#fix invalid dates
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

invalid_dates = df[df['Date'].isnull()]

print("Total Invalid Dates:", len(invalid_dates))
print(invalid_dates)

df = pd.read_csv("supply_chain.csv")

print(df['Date'].unique())

#correct the date format

print("Invalid Dates:", df['Date'].isnull().sum())


# Calculate IQR for Units_Sold

Q1 = df['Units_Sold'].quantile(0.25)

Q3 = df['Units_Sold'].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR

upper_limit = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

outliers = df[
    (df['Units_Sold'] < lower_limit) |
    (df['Units_Sold'] > upper_limit)
]

print("Total Outliers:", len(outliers))

print(outliers[['SKU_ID', 'Units_Sold']].head(20))

import matplotlib.pyplot as plt
import seaborn as sns

sns.boxplot(x=df['Units_Sold'])

plt.title("Outlier Detection - Units Sold")

plt.show()

df['Units_Sold'] = df['Units_Sold'].clip(
    lower=lower_limit,
    upper=upper_limit
)

df = df[
    (df['Units_Sold'] >= lower_limit) &
    (df['Units_Sold'] <= upper_limit)
]

# Standardize column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
)
print(df.columns.tolist())

df.columns = (
    df.columns
    .str.replace(r'[^a-z0-9_]', '', regex=True)
)
print(df.columns.tolist())

print(df.dtypes)

numeric_columns = [
    'units_sold',
    'inventory_level',
    'unit_cost',
    'unit_price',
    'order_quantity'
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

    print(df.info())
print(df.head())

df.to_csv(
    "cleaned_supply_chain.csv",
    index=False
)

print("Cleaned dataset saved successfully!")