#!/usr/bin/env python3
"""
Download AI4I 2020 Predictive Maintenance Dataset from UCI Repository
Saves it to the data/raw/ directory and creates a processed version.
"""

from ucimlrepo import fetch_ucirepo
import pandas as pd
import os

DATA_RAW_DIR = "data/raw"
DATA_PROCESSED_DIR = "data/processed"

os.makedirs(DATA_RAW_DIR, exist_ok=True)
os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)

print("=" * 60)
print("Downloading AI4I 2020 Predictive Maintenance Dataset")
print("=" * 60)

# Fetch dataset by ID (601 = AI4I 2020)
dataset = fetch_ucirepo(id=601)

# Print dataset metadata
print("\n=== DATASET METADATA ===")
print(f"Name: {dataset.metadata.name}")
print(f"URL: {dataset.metadata.url}")
print(f"# Instances: {dataset.metadata.num_instances}")
print(f"# Features: {dataset.metadata.num_features}")

if hasattr(dataset.metadata, 'intro_paper') and dataset.metadata.intro_paper:
    print(f"Intro Paper: {dataset.metadata.intro_paper}")

if hasattr(dataset.metadata, 'additional_info') and dataset.metadata.additional_info:
    info = dataset.metadata.additional_info
    if hasattr(info, 'summary') and info.summary:
        print(f"\nSummary: {info.summary}")

# Get features and targets
X = dataset.data.features  # DataFrame with 6 feature columns
y = dataset.data.targets   # DataFrame with 6 target columns

print(f"\n=== FEATURES ({X.shape[1]} columns) ===")
print(list(X.columns))

print(f"\n=== TARGETS ({y.shape[1]} columns) ===")
print(list(y.columns))

# Combine into a single dataframe
df = X.copy()
for col in y.columns:
    df[col] = y[col].values

print("\n=== FIRST 10 ROWS ===")
print(df.head(10).to_string())

print("\n=== DATA INFO ===")
print(f"Shape: {df.shape}")
print(f"\nData types:")
print(df.dtypes.to_string())
print(f"\nMissing values:")
print(df.isnull().sum().to_string())
print(f"\nBasic statistics:")
print(df.describe().to_string())

# Failure distribution (column name has a space: 'Machine failure')
target_col = 'Machine failure'
print(f"\n=== FAILURE DISTRIBUTION ===")
failure_counts = df[target_col].value_counts()
for label, count in failure_counts.items():
    pct = count / len(df) * 100
    print(f"  {target_col} = {label}: {count} ({pct:.2f}%)")

# Failure type columns
failure_type_cols = [c for c in df.columns if c in ['TWF', 'HDF', 'PWF', 'OSF', 'RNF']]
if failure_type_cols:
    print("\n=== FAILURE TYPE DISTRIBUTION ===")
    for col in failure_type_cols:
        count = df[col].sum()
        print(f"  {col}: {int(count)} occurrences")

# Save raw data
raw_path = os.path.join(DATA_RAW_DIR, "ai4i2020_raw.csv")
df.to_csv(raw_path, index=False)
print(f"\n[OK] Raw dataset saved to: {raw_path}")

# Save a clean preprocessed version
df_clean = df.copy()

# Drop identifier columns if they exist
id_cols = [c for c in df_clean.columns if c.lower() in ['udi', 'product id', 'product_id']]
for c in id_cols:
    df_clean = df_clean.drop(columns=[c])
    print(f"  Dropped identifier column: {c}")

# Save processed data
processed_path = os.path.join(DATA_PROCESSED_DIR, "ai4i2020_processed.csv")
df_clean.to_csv(processed_path, index=False)
print(f"[OK] Processed dataset saved to: {processed_path}")

# Print column summary for modeling
print("\n=== FINAL FEATURES FOR MODELING ===")
numeric_cols = df_clean.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df_clean.select_dtypes(include=['object', 'category']).columns.tolist()
print(f"Numerical features ({len(numeric_cols)}): {numeric_cols}")
print(f"Categorical features ({len(categorical_cols)}): {categorical_cols}")
print(f"Target: {target_col}")

print("\n" + "=" * 60)
print("Download complete!")
print("=" * 60)
