
import requests

url = "https://geoportal.sgb.gov.br/server/rest/services/geologia/ocorrencias/MapServer/0/query?where=UF%3D%27MG%27&outFields=*&returnGeometry=true&outSR=4326&f=geojson"

response = requests.get(url)
response.raise_for_status()

data = response.json()

with open("sgb_mineral_occurrences_mg.geojson", "w", encoding="utf-8") as file:
    file.write(response.text)

print("Download successful!")
print("Number of records:", len(data["features"]))

count_url = "https://geoportal.sgb.gov.br/server/rest/services/geologia/ocorrencias/MapServer/0/query"

count_response = requests.get(
    count_url,
    params={
        "where": "UF='MG'",
        "returnCountOnly": "true",
        "f": "json"
    }
)

count_response.raise_for_status()
count_data = count_response.json()

print("Total records available:", count_data["count"])
print("Records downloaded:", len(data["features"]))

