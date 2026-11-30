import asyncio
import os
from typing import Any

import httpx2
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from dotenv import load_dotenv

load_dotenv()

mcp = MCPServer("airport_queue")

SWEDAVIA_API_URL = "https://api.swedavia.se/waittimepublic/v2/airports/ARN"


async def make_swedavia_request(url: str) -> dict[str | None] | None:
    headers = {"Accept": "application/json",
               "Ocp-Apim-Subscription-Key": os.getenv("SWEDAVIA_API_KEY")}
    async with httpx2.AsyncClient(follow_redirects=True) as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

waiting_time_results = asyncio.run(make_swedavia_request(SWEDAVIA_API_URL))
print(waiting_time_results)
