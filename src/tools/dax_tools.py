from typing import Any
from services.dax_service import execute_dax_query


def register_dax_tools(mcp: Any) -> None:
    """Register DAX query execution tools."""

    @mcp.tool(
        name="execute_dax_query",
        title="Execute DAX Query",
        description=(
            "Executes an approved, read-only DAX query against a specified "
            "Power BI semantic model. Requires workspace_id, "
            "semantic_model_id and dax_query. "
            "Currently uses predefined dummy results; it does not "
            "connect to Power BI."
        )
    )
    def execute_dax_query_tool(
        workspace_id: str,
        semantic_model_id: str,
        dax_query: str
    ) -> dict:

        if not workspace_id or not workspace_id.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_WORKSPACE_ID",
                    "message": "workspace_id must not be empty."
                }
            }

        if not semantic_model_id or not semantic_model_id.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_MODEL_ID",
                    "message": "semantic_model_id must not be empty."
                }
            }

        if not dax_query or not dax_query.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_DAX_QUERY",
                    "message": "dax_query must not be empty."
                }
            }

        return execute_dax_query(
            workspace_id=workspace_id,
            semantic_model_id=semantic_model_id,
            dax_query=dax_query
        )
