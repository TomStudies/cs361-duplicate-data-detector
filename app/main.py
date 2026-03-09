import json
from typing import Any, List
from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/duplicates")
async def check_duplicates(data: List[Any] = Body(...)):
    # Create a dictionary of the occurrences of each stringified
    occurrences = {}

    for idx, item in enumerate(data):
        # Stringify each JSON object in the list to use as a dictionary key
        # sort_keys=True ensures that the order of keys in dictionaries doesn't matter
        # (Not an issue for my application, but maybe useful for others)
        item_str = json.dumps(item, sort_keys=True)

        # Keep track of the indexes of each JSON object as it appears
        if item_str not in occurrences:
            occurrences[item_str] = []
        occurrences[item_str].append(idx)

    duplicates = []
    for indices in occurrences.values():
        # If the object has appeared more than once, record them in the response
        if len(indices) > 1:
            for idx in indices:
                duplicates.append({str(idx): data[idx]})

    return duplicates