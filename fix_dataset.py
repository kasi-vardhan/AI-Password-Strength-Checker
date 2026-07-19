import pandas as pd

file_path = "dataset/password_strength.xlsx/data.csv"

# Read with error handling - skip bad lines
df = pd.read_csv(file_path, sep=",", header=0, on_bad_lines='skip')

print(f"Successfully loaded!")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"First few rows:\n{df.head()}")
print(f"\nData types:\n{df.dtypes}")

# Save cleaned version
df.to_csv(file_path, index=False)
print("\nCleaned dataset saved!")
