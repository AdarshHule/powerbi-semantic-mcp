from typing import Any
from fastmcp import FastMCP
from tools.workspace_tools import register_workspace_tools
from tools.semantic_model_tools import register_semantic_model_tools
from tools.schema_tools import register_schema_tools
from tools.dax_tools import register_dax_tools

# Initialize the MCP server
mcp = FastMCP(
    name="powerbi-semantic-mcp"
)

register_workspace_tools(mcp)
register_semantic_model_tools(mcp)
register_schema_tools(mcp)
register_dax_tools(mcp)

# Register our first MCP tool
@mcp.tool(
    name="health_check",
    title="Health Check",
    description=(
        "Checks whether the Power BI Semantic MCP "
        "server is running."
    )
)
def health_check() -> dict[str, Any]:
    """
    Returns the current health status of the MCP server.
    """

    return {
        "status": "success",
        "data": {
            "service": "powerbi-semantic-mcp",
            "health": "healthy",
            "environment": "local-development",
            "data_source": "dummy"
        }
    }


# Start the MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
