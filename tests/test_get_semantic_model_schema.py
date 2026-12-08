from test_helper import run

run("get_semantic_model_schema", [
    {
        "name": "Finance model schema",
        "arguments": {
            "model_id": "model_finance_001"
        }
    },
    {
        "name": "Model without schema",
        "arguments": {
            "model_id": "model_sales_001"
        }
    },
    {
        "name": "Unknown model",
        "arguments": {
            "model_id": "model_unknown_999"
        }
    }
])
