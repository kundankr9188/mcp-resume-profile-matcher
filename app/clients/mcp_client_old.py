from typing import Any


class MCPClient:
    def __init__(self, server: Any):
        self.server = server
        self.connected = False

    def connect(self) -> dict[str, str]:
        if self.server is None:
            return {"error": "No MCP server configured"}
        self.connected = True
        return {"status": "connected"}

    def list_tools(self) -> Any:
        if not self.connected:
            return {"error": "Client not connected"}
        if not hasattr(self.server, "list_tools"):
            return {"error": "Server does not support tool discovery"}
        return self.server.list_tools()

    def call_tool(self, tool_name: str, params: dict[str, Any]) -> Any:
        if not self.connected:
            return {"error": "Client not connected"}

        if not hasattr(self.server, tool_name):
            return {"error": f"Tool not found: {tool_name}"}

        tool = getattr(self.server, tool_name)
        try:
            if isinstance(params, dict):
                return tool(**params)
            return tool(params)
        except TypeError:
            return {"error": "Invalid parameters for tool"}
        except Exception as exc:
            return {"error": str(exc)}
