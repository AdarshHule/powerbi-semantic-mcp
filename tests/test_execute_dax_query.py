from test_helper import run

VALID_QUERY = """
EVALUATE
ROW(
    "Total Actuals",
    [Total Actuals]
)
"""

INVALID_QUERY = """
EVALUATE
FactActuals
"""

run("execute_dax_query", [
    {
        "name": "Approved DAX query",
        "arguments": {
            "workspace_id": "ws_finance_001",
            "semantic_model_id": "model_finance_001",
            "dax_query": VALID_QUERY
        }
    },
    {
        "name": "Unapproved DAX query",
        "arguments": {
            "workspace_id": "ws_finance_001",
            "semantic_model_id": "model_finance_001",
            "dax_query": INVALID_QUERY
        }
    },
    {
        "name": "Unknown semantic model",
        "arguments": {
            "workspace_id": "ws_finance_001",
            "semantic_model_id": "model_unknown_999",
            "dax_query": VALID_QUERY
        }
    },
    {
        "name": "Wrong workspace",
        "arguments": {
            "workspace_id": "ws_sales_001",
            "semantic_model_id": "model_finance_001",
            "dax_query": VALID_QUERY
        }
    },
    {
        "name": "Empty DAX query",
        "arguments": {
            "workspace_id": "ws_finance_001",
            "semantic_model_id": "model_finance_001",
            "dax_query": ""
        }
    }
])
