
import requests

url = "https://geoportal.sgb.gov.br/server/rest/services/geologia/litoestratigrafia_estados/MapServer/8/query"

# 1. Find the total number of geological units
count_params = {
    "where": "1=1",
    "returnCountOnly": "true",
    "f": "json"
}

count_response = requests.get(url, params=count_params)
count_response.raise_for_status()

count_data = count_response.json()

print("Total geological units:", count_data["count"])

# 2. Retrieve five sample geological records

sample_params = {
    "where": "1=1",
    "outFields": "*",
    "returnGeometry": "false",
    "f": "json"
}

sample_response = requests.get(url, params=sample_params)
sample_response.raise_for_status()

sample_data = sample_response.json()

print("\nFive sample geological records:")

for feature in sample_data["features"][:5]:
    print("\n-------------------------")
    for field, value in feature["attributes"].items():
        print(field, ":", value)


