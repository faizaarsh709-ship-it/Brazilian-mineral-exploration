import geopandas as gpd
import geobr
import pandas as pd

# Load municipality boundaries
mg = geobr.read_municipality(
    code_muni="MG",
    year=2022
)

# Load geological data
geology = gpd.read_file(
    "minas_gerais_geological_data.geojson"
)

print("Municipalities loaded:", len(mg))
print("Geological units loaded:", len(geology))

# Keep only the important geological information
geology = geology[
    ["SIGLA", "NOME", "LITOTIPOS", "IDADE_MIN", "IDADE_MAX", "geometry"]
]

# Keep municipality names and codes
mg = mg[
    ["code_muni", "name_muni", "geometry"]
]

# Convert both datasets to the same projected coordinate system
mg = mg.to_crs(epsg=5880)
geology = geology.to_crs(epsg=5880)

# Find where geological polygons intersect municipalities
combined = gpd.overlay(
    mg,
    geology,
    how="intersection"
)

# Calculate the area of each intersection
combined["Area_km2"] = (
    combined.geometry.area / 1_000_000
)

# Display results
print("\nCombined dataset dimensions:")
print(combined.shape)

print("\nFirst five combined records:")
print(
    combined[
        [
            "name_muni",
            "SIGLA",
            "NOME",
            "LITOTIPOS",
            "Area_km2"
        ]
    ].head()
)

print("\nNumber of municipalities represented:")
print(combined["name_muni"].nunique())

print("\nTotal geological intersections:")
print(len(combined))

# Summarize geological information by municipality

geology_summary = combined.groupby("name_muni").agg(
    Geological_units=("SIGLA", "nunique"),
    Different_lithologies=("LITOTIPOS", "nunique"),
    Total_geological_area_km2=("Area_km2", "sum"),
    Average_min_age=("IDADE_MIN", "mean"),
    Average_max_age=("IDADE_MAX", "mean")
).reset_index()

print("\nGeological summary dimensions:")
print(geology_summary.shape)

print("\nFirst ten municipalities:")
print(geology_summary.head(10))

print("\nMissing values:")
print(geology_summary.isnull().sum())

# Save geological summary as CSV

geology_summary.to_csv(
    "minas_gerais_geological_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nGeological summary saved successfully!")

# Check the saved file
saved_geology = pd.read_csv(
    "minas_gerais_geological_summary.csv"
)

print("\nSaved dataset dimensions:")
print(saved_geology.shape)

print("\nSaved dataset preview:")
print(saved_geology.head())