
import requests
import json
import os
import time

url = "https://geoportal.sgb.gov.br/server/rest/services/geologia/litoestratigrafia_estados/MapServer/8/query"

output_file = "minas_gerais_geological_data.geojson"

# Step 1: Get all geological IDs

response = requests.get(
    url,
    params={
        "where": "1=1",
        "returnIdsOnly": "true",
        "f": "json"
    },
    timeout=120
)

response.raise_for_status()

object_ids = response.json()["objectIds"]

print("Total geological IDs:", len(object_ids))


# Step 2: Load previously saved progress

if os.path.exists(output_file):

    with open(output_file, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    all_features = saved_data["features"]

else:
    all_features = []

downloaded_ids = {
    feature["properties"]["OBJECTID"]
    for feature in all_features
}

print("Previously saved records:", len(downloaded_ids))


# Step 3: Save progress

def save_progress():

    geojson_data = {
        "type": "FeatureCollection",
        "features": all_features
    }

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(geojson_data, file, ensure_ascii=False)


# Step 4: Download a batch, with retries and smaller batches

def download_batch(batch_ids):

    params = {
        "objectIds": ",".join(map(str, batch_ids)),
        "outFields": "*",
        "returnGeometry": "true",
        "outSR": 4326,
        "f": "geojson"
    }

    for attempt in range(3):

        try:
            response = requests.get(
                url,
                params=params,
                timeout=120
            )

            response.raise_for_status()

            data = response.json()

            if "features" not in data:
                raise ValueError(data)

            return data["features"]

        except Exception as error:

            print("Retry", attempt + 1, ":", error)
            time.sleep(3)

    # If the batch keeps failing, split it into smaller batches

    if len(batch_ids) > 1:

        middle = len(batch_ids) // 2

        print("Splitting batch into smaller parts...")

        first = download_batch(batch_ids[:middle])
        second = download_batch(batch_ids[middle:])

        return first + second

    raise RuntimeError(
        "Could not download geological ID: " + str(batch_ids[0])
    )


# Step 5: Download remaining records

batch_size = 100

remaining_ids = [
    oid for oid in object_ids
    if oid not in downloaded_ids
]

for start in range(0, len(remaining_ids), batch_size):

    batch_ids = remaining_ids[start:start + batch_size]

    features = download_batch(batch_ids)

    all_features.extend(features)

    save_progress()

    print(
        "Saved records:",
        len(all_features),
        "/",
        len(object_ids)
    )

    time.sleep(0.5)


print("\nDownload completed!")
print("Total saved geological records:", len(all_features))
print("Saved file:", output_file)

