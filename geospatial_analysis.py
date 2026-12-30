import geopandas as gpd
import geobr
import matplotlib.pyplot as plt

print("My first Geospatial Analysis Project")

# Download municipality boundaries for Minas Gerais
mg = geobr.read_municipality(
    code_muni="MG",
    year=2022
)

# Display basic information
print("Number of municipalities:", len(mg))
print("Dataset columns:")
print(mg.columns)


# Find Itabira municipality
itabira = mg[mg["name_muni"] == "Itabira"]


# Convert geographic coordinates to a projected coordinate system
itabira_projected = itabira.to_crs(epsg=31983)

# Calculate area in square kilometres
itabira_area = itabira_projected.geometry.area.sum() / 1_000_000

# Display the result
print("Area of Itabira:", round(itabira_area, 2), "km²")

# Calculate the geographical centre of Itabira
itabira_centroid = itabira_projected.geometry.centroid

# Convert the centre coordinates into longitude and latitude
centroid_wgs84 = itabira_centroid.to_crs(epsg=4326)

print("Itabira Centre Coordinates:")
print("Longitude:", centroid_wgs84.x.iloc[0])
print("Latitude:", centroid_wgs84.y.iloc[0])

# Check if Itabira was found
print("Number of Itabira records:", len(itabira))

# Display information about Itabira
print("\nInformation about Itabira:")
print(itabira[["name_muni", "code_muni", "name_state", "year"]])

# Create the map
fig, ax = plt.subplots(figsize=(10, 10))

# Show all municipalities in light green
mg.plot(
    ax=ax,
    color="lightgreen",
    edgecolor="black"
)

# Highlight Itabira in red
itabira.plot(
    ax=ax,
    color="red",
    edgecolor="black"
)

# Convert centroid to the map's coordinate system
centroid_map = itabira_centroid.to_crs(mg.crs)

# Display the centre as a blue star
centroid_map.plot(
    ax=ax,
    color="blue",
    markersize=100,
    marker="*"
)

plt.title("Itabira Municipality, Minas Gerais, Brazil")
plt.axis("off")
plt.show()

plt.title("Municipalities of Minas Gerais, Brazil")
plt.axis("off")
plt.show()
