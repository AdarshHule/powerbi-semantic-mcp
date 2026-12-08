import re
from typing import Any
from services.semantic_model_service import get_semantic_model_details

MAX_QUERY_LENGTH = 2000
MAX_RESULT_ROWS = 100

# These are the only approved query patterns in this prototype.
APPROVED_QUERIES = {
    'EVALUATE ROW("Total Actuals", [Total Actuals])': {
        "columns": ["Total Actuals"],
        "rows": [
            {"Total Actuals": 1250000.00}
        ]
    },
    'EVALUATE ROW("Transaction Count", [Transaction Count])': {
        "columns": ["Transaction Count"],
        "rows": [
            {"Transaction Count": 842}
        ]
    }
}


def normalize_query(query: str) -> str:
    """Normalise whitespace and punctuation for query matching."""

    query = " ".join(query.split())

    query = re.sub(
        r"\s*([(),])\s*",
        r"\1",
        query
    )

    return query.casefold()

def execute_dax_query(
    workspace_id: str,
    semantic_model_id: str,
    dax_query: str
) -> dict[str, Any]:

    # Check query length before processing.
    if len(dax_query) > MAX_QUERY_LENGTH:
        return {
            "status": "error",
            "error": {
                "code": "QUERY_TOO_LARGE",
                "message": "DAX query exceeds the maximum allowed length."
            }
        }

    # Verify that the model exists.
    model = get_semantic_model_details(semantic_model_id)

    if model is None:
        return {
            "status": "error",
            "error": {
                "code": "SEMANTIC_MODEL_NOT_FOUND",
                "message": f"Model '{semantic_model_id}' does not exist."
            }
        }

    # Verify that the model belongs to the supplied workspace.
    if model.get("workspace_id") != workspace_id:
        return {
            "status": "error",
            "error": {
                "code": "MODEL_WORKSPACE_MISMATCH",
                "message": "The semantic model does not belong to this workspace."
            }
        }

    # Only the finance model has approved queries in this prototype.
    if semantic_model_id != "model_finance_001":
        return {
            "status": "error",
            "error": {
                "code": "QUERY_NOT_ALLOWED",
                "message": "No approved DAX queries are configured for this model."
            }
        }

    # Match against the exact approved query patterns.
    normalised_query = normalize_query(dax_query)

    normalised_approved_queries = {
    normalize_query(query): result
        for query, result in APPROVED_QUERIES.items()
    }

    approved_result = normalised_approved_queries.get(normalised_query)

    if approved_result is None:
        return {
            "status": "error",
            "error": {
                "code": "QUERY_NOT_ALLOWED",
                "message": "This DAX query is not in the approved query list."
            }
        }

    rows = approved_result["rows"][:MAX_RESULT_ROWS]

    return {
        "status": "success",
        "data": {
            "workspace_id": workspace_id,
            "semantic_model_id": semantic_model_id,
            "columns": approved_result["columns"],
            "rows": rows,
            "row_count": len(rows),
            "execution_mode": "dummy_simulation"
        }
    }
