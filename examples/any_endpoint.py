"""Call any path with request() and handle API errors."""

from bricktrack import BrickTrackAPIError, BrickTrackClient, JsonResponse

with BrickTrackClient() as client:  # reads BRICKTRACK_API_KEY
    try:
        response = client.request("GET", "/account")
        if isinstance(response, JsonResponse):
            print(response.data)
    except BrickTrackAPIError as error:
        print(f"HTTP {error.status}: {error}")
