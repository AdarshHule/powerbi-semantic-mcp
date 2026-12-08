from typing import Any
from services.semantic_model_service import get_semantic_model_details
from services.schema_service import get_semantic_model_schema


def register_schema_tools(mcp: Any) -> None:
    """Register semantic model schema tools."""

    @mcp.tool(
        name="get_semantic_model_schema",
        title="Get Semantic Model Schema",
        description=(
            "Retrieves tables, columns, measures and relationships "
            "for a semantic model. Currently uses dummy development data."
        )
    )
    def get_semantic_model_schema_tool(model_id: str) -> dict:

        if not model_id or not model_id.strip():
            return {
                "status": "error",
                "error": {
                    "code": "INVALID_MODEL_ID",
                    "message": "model_id must not be empty."
                }
            }

        model = get_semantic_model_details(model_id)

        if model is None:
            return {
                "status": "error",
                "error": {
                    "code": "SEMANTIC_MODEL_NOT_FOUND",
                    "message": f"Model '{model_id}' does not exist."
                }
            }

        schema = get_semantic_model_schema(model_id)

        if schema is None:
            return {
                "status": "error",
                "error": {
                    "code": "SCHEMA_NOT_AVAILABLE",
                    "message": "Schema metadata is not available for this model."
                }
            }

        return {
            "status": "success",
            "data": schema
        }
