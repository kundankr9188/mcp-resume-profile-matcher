import asyncio
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from app.clients.mcp_client import MCPClient


async def main():

    client = MCPClient()

    print("Connecting...")

    result = await client.connect()

    print(result)

    tools = await client.list_tools()

    print(tools)

    result = await client.call_tool(
        "list_directory",
        {
            "path": "app/data/resumes"
        }
    )

    print(result)

    await client.close()


if __name__ == "__main__":
    asyncio.run(main())