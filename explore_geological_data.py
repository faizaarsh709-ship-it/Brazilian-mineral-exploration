
import geopandas as gpd
import pandas as pd

# Load geological data
geology = gpd.read_file("minas_gerais_geological_data.geojson")

# Basic information
print("Dataset dimensions:")
print(geology.shape)

print("\nCoordinate reference system:")
print(geology.crs)

print("\nColumn names:")
print(geology.columns.tolist())

print("\nFirst five geological records:")
print(
    geology[
        ["SIGLA", "NOME", "LITOTIPOS", "IDADE_MIN", "IDADE_MAX"]
    ].head()
)

# Check missing values
print("\nMissing values in important columns:")
print(
    geology[
        ["NOME", "LITOTIPOS", "AMBIENTE_TECTONICO", "IDADE_MIN"]
    ].isnull().sum()
)

# Check duplicate IDs
print("\nUnique geological IDs:")
print(geology["OBJECTID"].nunique())

# Geometry information
print("\nGeometry types:")
print(geology.geometry.geom_type.value_counts())

print("\nEmpty geometries:")
print(geology.geometry.is_empty.sum())

import geobr

# Load Minas Gerais municipality boundaries
mg = geobr.read_municipality(
    code_muni="MG",
    year=2022
)

print("\nMunicipality coordinate system:")
print(mg.crs)

print("\nGeological coordinate system:")
print(geology.crs)

print("\nMunicipality geographic boundaries:")
print(mg.total_bounds)

print("\nGeological geographic boundaries:")
print(geology.total_bounds)

