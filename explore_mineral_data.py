import geopandas as gpd
import pandas as pd

# Load our mineral occurrence dataset
minerals = gpd.read_file("sgb_mineral_occurrences_mg.geojson")

# Display the first five records
print(minerals.head())

# Display the dataset information
print("\nDataset information:")
print(minerals.info())

# Display the dataset size
print("\nNumber of rows and columns:")
print(minerals.shape)

# Display all column names
print("\nColumn names:")
print(minerals.columns.tolist())


# Count the most frequently recorded mineral substances
print("\nTop 15 mineral substance entries:")

print(
    minerals["SUBSTANCIAS"]
    .value_counts()
    .head(15)
)

# Count records by municipality
print("\nTop 15 municipalities by number of records:")

print(
    minerals["MUNICIPIO"]
    .value_counts()
    .head(15)
)

# Check missing values
print("\nMissing values in each column:")

print(
    minerals.isnull()
    .sum()
    .sort_values(ascending=False)
    .head(15)
)

import matplotlib.pyplot as plt
import geobr
import matplotlib.pyplot as plt
import geobr

# Load the municipalities of Minas Gerais
mg = geobr.read_municipality(code_muni="MG", year=2022)

# Make both datasets use the same coordinate system
mg = mg.to_crs(minerals.crs)

# Draw the map
fig, ax = plt.subplots(figsize=(10, 10))

# Draw municipality boundaries
mg.boundary.plot(
    ax=ax,
    color="gray",
    linewidth=0.4
)

# Plot all mineral occurrence records
minerals.plot(
    ax=ax,
    color="darkred",
    markersize=2,
    alpha=0.5
)

# Add title and labels
ax.set_title(
    "Distribution of Mineral Occurrences in Minas Gerais",
    fontsize=14
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

plt.tight_layout()
plt.show()

# Check the coordinate reference system
print("\nMineral dataset CRS:")
print(minerals.crs)

# Check the geographical boundaries of the dataset
print("\nGeographical bounds:")
print(minerals.total_bounds)
print("\n===== NEW CODE IS RUNNING =====")

# Filter gold occurrence records
gold = minerals[
    minerals["SUBSTANCIAS"].str.contains(
        "Ouro",
        case=False,
        na=False
    )
]

# Count gold records by municipality
gold_by_municipality = (
    gold["MUNICIPIO"]
    .value_counts()
    .head(10)
)

print("\nTop 10 municipalities with gold records:")
print(gold_by_municipality)

# Create a map of gold occurrences
fig, ax = plt.subplots(figsize=(10, 10))

# Draw Minas Gerais municipality boundaries
mg.boundary.plot(
    ax=ax,
    color="gray",
    linewidth=0.4
)

# Plot gold occurrence records
gold.plot(
    ax=ax,
    color="gold",
    markersize=8,
    alpha=0.7,
    label="Gold occurrences"
)

# Add map title and labels
ax.set_title(
    "Gold Occurrences in Minas Gerais, Brazil",
    fontsize=14
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.legend()

plt.tight_layout()
plt.show()

# Filter iron occurrence records
iron = minerals[
    minerals["SUBSTANCIAS"].str.contains(
        "Ferro",
        case=False,
        na=False
    )
]

# Count iron records by municipality
iron_by_municipality = (
    iron["MUNICIPIO"]
    .value_counts()
    .head(10)
)

print("\nTop 10 municipalities with iron records:")
print(iron_by_municipality)

# Create a map of iron occurrences
fig, ax = plt.subplots(figsize=(10, 10))

# Draw Minas Gerais municipality boundaries
mg.boundary.plot(
    ax=ax,
    color="gray",
    linewidth=0.4
)

# Plot iron occurrence records
iron.plot(
    ax=ax,
    color="darkorange",
    markersize=8,
    alpha=0.7,
    label="Iron occurrences"
)

# Add title and labels
ax.set_title(
    "Iron Occurrences in Minas Gerais, Brazil",
    fontsize=14
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.legend()

plt.tight_layout()
plt.show()

# Compare gold and iron records by municipality
comparison = pd.concat(
    [
        gold_by_municipality.rename("Gold"),
        iron_by_municipality.rename("Iron")
    ],
    axis=1
).fillna(0).astype(int)

# Create a grouped bar chart
fig, ax = plt.subplots(figsize=(13, 7))

comparison.plot(
    kind="bar",
    ax=ax,
    color=["gold", "darkorange"],
    width=0.8
)

ax.set_title(
    "Comparison of Gold and Iron Records by Municipality",
    fontsize=14
)

ax.set_xlabel("Municipality")
ax.set_ylabel("Number of occurrence records")
ax.legend(title="Mineral")
ax.tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.show()

print("\nGold and iron comparison:")
print(comparison)

# Create a complete municipality-level dataset

municipality_analysis = pd.DataFrame({
    "MUNICIPIO": mg["name_muni"].values
})

# Count all gold records per municipality
gold_counts = gold["MUNICIPIO"].value_counts()

# Count all iron records per municipality
iron_counts = iron["MUNICIPIO"].value_counts()

# Add mineral counts to the municipality dataset
municipality_analysis["Gold_records"] = (
    municipality_analysis["MUNICIPIO"]
    .map(gold_counts)
    .fillna(0)
    .astype(int)
)

municipality_analysis["Iron_records"] = (
    municipality_analysis["MUNICIPIO"]
    .map(iron_counts)
    .fillna(0)
    .astype(int)
)

# Display the results
print("\nComplete municipality-level mineral dataset:")
print(municipality_analysis.head(20))

print("\nDataset dimensions:")
print(municipality_analysis.shape)

print("\nTotal gold records counted:")
print(municipality_analysis["Gold_records"].sum())

print("\nTotal iron records counted:")
print(municipality_analysis["Iron_records"].sum())

# Attach gold and iron counts to municipality boundaries
mg_analysis = mg.merge(
    municipality_analysis,
    left_on="name_muni",
    right_on="MUNICIPIO",
    how="left"
)

# Replace missing counts with zero
mg_analysis[["Gold_records", "Iron_records"]] = (
    mg_analysis[["Gold_records", "Iron_records"]]
    .fillna(0)
)

# Create gold choropleth map
fig, ax = plt.subplots(figsize=(12, 10))

mg_analysis.plot(
    column="Gold_records",
    cmap="YlOrRd",
    linewidth=0.3,
    edgecolor="gray",
    legend=True,
    ax=ax,
    missing_kwds={"color": "lightgray"}
)

ax.set_title(
    "Gold Occurrence Records by Municipality in Minas Gerais",
    fontsize=13,
    pad=20
)

ax.set_axis_off()

plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.show()

# Create iron occurrence choropleth map
fig, ax = plt.subplots(figsize=(12, 10))

mg_analysis.plot(
    column="Iron_records",
    cmap="YlOrBr",
    linewidth=0.3,
    edgecolor="gray",
    legend=True,
    ax=ax
)

ax.set_title(
    "Iron Occurrence Records by Municipality in Minas Gerais",
    fontsize=13,
    pad=20
)

ax.set_axis_off()

plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.show()

# Calculate correlation between gold and iron records
correlation = municipality_analysis[
    ["Gold_records", "Iron_records"]
].corr()

print("\nCorrelation between gold and iron records:")
print(correlation)

# Create a scatter plot
plt.figure(figsize=(9, 6))

plt.scatter(
    municipality_analysis["Gold_records"],
    municipality_analysis["Iron_records"],
    alpha=0.6
)

plt.title(
    "Relationship Between Gold and Iron Occurrence Records",
    fontsize=13
)

plt.xlabel("Gold occurrence records")
plt.ylabel("Iron occurrence records")

plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# Save municipality-level mineral dataset as CSV

municipality_analysis.to_csv(
    "minas_gerais_mineral_records_by_municipality.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV file saved successfully!")

# Verify the saved dataset
saved_data = pd.read_csv(
    "minas_gerais_mineral_records_by_municipality.csv"
)

print("\nSaved dataset preview:")
print(saved_data.head())

print("\nSaved dataset dimensions:")
print(saved_data.shape)

# Prepare geographical variables

# Convert municipality boundaries to a projected coordinate system
mg_projected = mg_analysis.to_crs(epsg=5880)

# Calculate municipality area in square kilometres
municipality_analysis["Area_km2"] = (
    mg_projected.geometry.area / 1_000_000
)

# Calculate municipality centroids
centroids = mg_projected.geometry.centroid

# Convert centroids back to longitude and latitude
centroids = centroids.to_crs(epsg=4326)

# Extract longitude and latitude
municipality_analysis["Longitude"] = centroids.x.values
municipality_analysis["Latitude"] = centroids.y.values

# Display the updated dataset
print("\nUpdated dataset with geographical variables:")
print(municipality_analysis.head(10))

print("\nUpdated dataset dimensions:")
print(municipality_analysis.shape)

# Save the expanded municipality dataset

municipality_analysis.to_csv(
    "minas_gerais_mineral_analysis_complete.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nComplete dataset saved successfully!")

# Read the saved file to verify it
complete_data = pd.read_csv(
    "minas_gerais_mineral_analysis_complete.csv"
)

print("\nSaved dataset dimensions:")
print(complete_data.shape)

print("\nSaved dataset columns:")
print(complete_data.columns.tolist())