import json
from pathlib import Path
from typing import Any


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "dummy_semantic_model_schemas.json"
)


def get_semantic_model_schema(model_id: str) -> dict[str, Any] | None:
    """Retrieve the schema of a semantic model."""

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    schemas = data.get("schemas", [])

    for schema in schemas:
        if schema.get("model_id") == model_id:
            return schema

    return None
