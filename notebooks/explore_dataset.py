
import pandas as pd

# ==========================================
# FOODFLOW - HISTORICAL DATA EXPLORATION
# ==========================================

FILE_PATH = "data/raw/historical/historical_deliveries.csv"

# Load CSV
df = pd.read_csv(FILE_PATH)

# 1. Display first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# 2. Dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# 4. Data types and non-null counts
print("\n========== DATASET INFORMATION ==========")
df.info()

# 5. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all").T)

# 6. Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 7. Missing-value percentages
print("\n========== MISSING VALUE PERCENTAGES ==========")
missing_percentage = (
    df.isnull().mean() * 100
).round(2)

print(missing_percentage)

# 8. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate rows:", df.duplicated().sum())

# 9. Unique values in important columns
columns_to_check = [
    "Weather_conditions",
    "Road_traffic_density",
    "Type_of_vehicle",
    "Type_of_order",
    "City"
]

for column in columns_to_check:
    if column in df.columns:
        print(f"\nValues in {column}:")
        print(df[column].value_counts(dropna=False))

# 10. Save dataset profile
profile = pd.DataFrame({
    "column": df.columns,
    "data_type": df.dtypes.astype(str).values,
    "missing_values": df.isnull().sum().values,
    "unique_values": df.nunique().values
})

profile.to_csv(
    "reports/dataset_profile.csv",
    index=False
)

print("\nDataset profile saved!")
print("EXPLORATION COMPLETED!")
