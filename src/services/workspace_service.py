import json
from pathlib import Path
from typing import Any


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "dummy_workspaces.json"
)


def get_workspaces() -> dict[str, Any]:
    """Retrieve workspace records from the dummy data source."""

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    workspaces = data.get("workspaces", [])

    return {
        "total_count": len(workspaces),
        "workspaces": workspaces
    }
