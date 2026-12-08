from test_helper import run

run("get_semantic_model_details", [
    {
        "name": "Valid finance model",
        "arguments": {
            "model_id": "model_finance_001"
        }
    },
    {
        "name": "Unknown model",
        "arguments": {
            "model_id": "model_unknown_999"
        }
    },
    {
        "name": "Empty model ID",
        "arguments": {
            "model_id": ""
        }
    }
])
