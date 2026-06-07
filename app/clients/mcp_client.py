from mcp import ClientSession
from mcp.client.stdio import (
    stdio_client,
    StdioServerParameters
)


class MCPClient:

    async def connect(self):

        server_params = StdioServerParameters(
            command="python",
            args=["filesystem_mcp_server.py"]
        )

        self.transport = stdio_client(server_params)

        self.read_stream, self.write_stream = (
            await self.transport.__aenter__()
        )

        self.session = ClientSession(
            self.read_stream,
            self.write_stream
        )

        await self.session.__aenter__()

        await self.session.initialize()

        return {"status": "connected"}

    async def list_tools(self):
        return await self.session.list_tools()

    async def call_tool(self, tool_name, params):
        return await self.session.call_tool(
            tool_name,
            params
        )

    async def close(self):

        await self.session.__aexit__(
            None,
            None,
            None
        )

        await self.transport.__aexit__(
            None,
            None,
            None
        )