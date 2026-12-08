from typing import Any

from services.semantic_model_service import (
    get_semantic_models,
    get_semantic_model_details
)


def register_semantic_model_tools(mcp: Any) -> None:
    """Register semantic model-related MCP tools."""

    @mcp.tool(
        name="list_semantic_models",
        title="List Power BI Semantic Models",
        description=(
            "Lists semantic models belonging to a specified Power BI workspace. "
            "Currently uses dummy development data."
        )
    )
    def list_semantic_models(workspace_id: str) -> dict:

        if not workspace_id or not workspace_id.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_WORKSPACE_ID",
                    "message": "workspace_id must not be empty."
                }
            }

        result = get_semantic_models(workspace_id)

        if not result["workspace_exists"]:
            return {
                "status": "error",
                "error": {
                    "code": "WORKSPACE_NOT_FOUND",
                    "message": f"Workspace '{workspace_id}' does not exist."
                }
            }

        return {
            "status": "success",
            "data": {
                "total_count": result["total_count"],
                "workspace_id": result["workspace_id"],
                "semantic_models": result["semantic_models"]
            }
        }

    @mcp.tool(
        name="get_semantic_model_details",
        title="Get Semantic Model Details",
        description=(
            "Retrieves details of a specific Power BI semantic model "
            "using its model ID. Currently uses dummy development data."
        )
    )
    def get_semantic_model_details_tool(model_id: str) -> dict:

        if not model_id or not model_id.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_MODEL_ID",
                    "message": "model_id must not be empty."
                }
            }

        result = get_semantic_model_details(model_id)

        if result is None:
            return {
                "status": "error",
                "error": {
                    "code": "SEMANTIC_MODEL_NOT_FOUND",
                    "message": f"Semantic model '{model_id}' does not exist."
                }
            }

        return {
            "status": "success",
            "data": result
        }
