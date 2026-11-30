"""Call the featured endpoint and print the JSON result."""

import json
import os

from bricktrack import BrickTrackClient

with BrickTrackClient(os.environ["BRICKTRACK_API_KEY"]) as client:
    response = client.search_sets(query="millennium falcon")
    print(json.dumps(response.data, indent=2))
