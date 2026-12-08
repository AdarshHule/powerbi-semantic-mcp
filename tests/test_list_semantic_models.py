from test_helper import run

run("list_semantic_models", [
    {
        "name": "Valid finance workspace",
        "arguments": {
            "workspace_id": "ws_finance_001"
        }
    },
    {
        "name": "Invalid workspace",
        "arguments": {
            "workspace_id": "ws_unknown_999"
        }
    },
    {
        "name": "Empty workspace ID",
        "arguments": {
            "workspace_id": ""
        }
    }
])
