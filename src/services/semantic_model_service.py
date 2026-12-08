import json
from pathlib import Path
from typing import Any

from services.workspace_service import get_workspaces


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "dummy_semantic_models.json"
)


def load_semantic_models() -> list[dict[str, Any]]:
    """Load semantic models from the dummy data source."""

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data.get("semantic_models", [])


def get_semantic_models(workspace_id: str) -> dict[str, Any]:
    """Retrieve semantic models belonging to a workspace."""

    all_workspaces = get_workspaces()["workspaces"]

    workspace_exists = any(
        workspace["workspace_id"] == workspace_id
        for workspace in all_workspaces
    )

    all_models = load_semantic_models()

    matching_models = [
        model
        for model in all_models
        if model.get("workspace_id") == workspace_id
    ]

    return {
        "workspace_exists": workspace_exists,
        "total_count": len(matching_models),
        "workspace_id": workspace_id,
        "semantic_models": matching_models
    }


def get_semantic_model_details(model_id: str) -> dict[str, Any] | None:
    """Retrieve details of a specific semantic model."""

    all_models = load_semantic_models()

    for model in all_models:
        if model.get("model_id") == model_id:
            return model

    return None
