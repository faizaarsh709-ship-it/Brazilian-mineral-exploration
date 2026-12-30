import pandas as pd

# Load the two municipal datasets
minerals = pd.read_csv(
    "minas_gerais_mineral_analysis_complete.csv"
)

geology = pd.read_csv(
    "minas_gerais_geological_summary.csv"
)

print("Mineral dataset:", minerals.shape)
print("Geological dataset:", geology.shape)

# Prepare municipality names for matching
minerals["MUNICIPIO"] = (
    minerals["MUNICIPIO"].str.strip().str.upper()
)

geology["name_muni"] = (
    geology["name_muni"].str.strip().str.upper()
)

# Merge the datasets
integrated = minerals.merge(
    geology,
    left_on="MUNICIPIO",
    right_on="name_muni",
    how="left",
    validate="one_to_one",
    indicator=True
)

# Check the results
print("\nIntegrated dataset dimensions:")
print(integrated.shape)

print("\nMerge results:")
print(integrated["_merge"].value_counts())

print("\nMissing values:")
print(integrated.isnull().sum())

# Remove the extra municipality name and merge indicator
integrated = integrated.drop(
    columns=["name_muni", "_merge"]
)

# Save the integrated dataset
integrated.to_csv(
    "minas_gerais_integrated_mineral_geological_data.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nIntegrated dataset saved successfully!")

# Verify the saved file
saved_data = pd.read_csv(
    "minas_gerais_integrated_mineral_geological_data.csv"
)

print("\nSaved dataset dimensions:")
print(saved_data.shape)

print("\nFinal dataset columns:")
print(saved_data.columns.tolist())

print("\nFirst five rows:")
print(saved_data.head())