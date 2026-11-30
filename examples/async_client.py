"""Use the asyncio client."""

import asyncio

from bricktrack import AsyncBrickTrackClient


async def main() -> None:
    async with AsyncBrickTrackClient() as client:  # reads BRICKTRACK_API_KEY
        response = await client.search_sets(query="millennium falcon")
        print(response.data)


asyncio.run(main())
