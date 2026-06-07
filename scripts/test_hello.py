import asyncio
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["filesystem_mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            print("Before initialize")

            await session.initialize()

            print("After initialize")

            tools = await session.list_tools()

            print(tools)


if __name__ == "__main__":
    asyncio.run(main())