import pandas as pd

df = pd.read_csv("healthcare-dataset-stroke-data.csv")

missing_values = df.isnull().sum().sum()
duplicates = df.duplicated().sum()

print("Missing values:", missing_values)
print("Duplicate records:", duplicates)

assert duplicates == 0, "Duplicate records found"

print("Automated validation completed successfully.")
