from typing import Any

from services.workspace_service import get_workspaces


def register_workspace_tools(mcp: Any) -> None:
    """Register workspace-related tools with the MCP server."""

    @mcp.tool(
        name="list_workspaces",
        title="List Power BI Workspaces",
        description=(
            "Lists available Power BI workspaces. "
            "Currently uses dummy development data."
        )
    )
    def list_workspaces() -> dict:
        """Return the available workspace records."""

        result = get_workspaces()

        return {
            "status": "success",
            "data": result
        }
