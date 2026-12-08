# Power BI Semantic MCP

A Python-based Model Context Protocol (MCP) server built using **FastMCP** to expose Power BI semantic model capabilities through structured tools.

This project is an independent prototype for the **Power BI Semantic MCP – Finance Use Case**. It explores MCP server development, semantic model discovery, schema retrieval, controlled DAX query handling, structured responses and error management.

> **Project status:** Initial prototype completed. Currently operates using dummy finance data. Live Power BI integration and authentication are not implemented.

---

## 1. Project Overview

The objective of this project is to develop an MCP server that enables AI agents and MCP clients to interact with Power BI semantic model information through a standardised set of tools.

The prototype provides capabilities for:

- Power BI workspace discovery.
- Semantic model discovery.
- Semantic model detail retrieval.
- Semantic model schema discovery.
- Controlled DAX query handling.
- Structured JSON responses and error handling.

The initial implementation uses local JSON datasets to simulate Power BI workspaces, semantic models, metadata and query results.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend development |
| FastMCP 2.x | MCP server implementation |
| Model Context Protocol | Communication between MCP clients and server |
| JSON | Dummy data storage |
| Asyncio | Asynchronous MCP client testing |
| Git | Version control |

---

## 3. Architecture

The project follows a modular architecture that separates MCP tool registration, business logic, configuration and data.

```text
powerbi-semantic-mcp/
│
├── src/
│   ├── server.py
│   │
│   ├── tools/
│   │   ├── workspace_tools.py
│   │   ├── semantic_model_tools.py
│   │   ├── schema_tools.py
│   │   └── dax_tools.py
│   │
│   ├── services/
│   │   ├── workspace_service.py
│   │   ├── semantic_model_service.py
│   │   ├── schema_service.py
│   │   └── dax_service.py
│   │
│   └── data/
│       ├── dummy_workspaces.json
│       ├── dummy_semantic_models.json
│       └── dummy_semantic_model_schemas.json
│
├── tests/
│   ├── test_helper.py
│   ├── test_health_check.py
│   ├── test_list_workspaces.py
│   ├── test_list_semantic_models.py
│   ├── test_get_semantic_model_details.py
│   ├── test_get_semantic_model_schema.py
│   └── test_execute_dax_query.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Architecture responsibilities

- **Server:** Initialises FastMCP and registers available tools.
- **Tools:** Define MCP tool interfaces, parameters and input validation.
- **Services:** Handle business logic and data retrieval.
- **Data:** Contains local JSON datasets used for simulation.
- **Tests:** Provide individual automated MCP client tests for each tool.

---

## 4. Available MCP Tools

The current implementation exposes six tools.

| Tool | Description |
|---|---|
| `health_check` | Checks whether the MCP server is operational. |
| `list_workspaces` | Retrieves available workspaces. |
| `list_semantic_models` | Retrieves semantic models belonging to a workspace. |
| `get_semantic_model_details` | Retrieves details of a specific semantic model. |
| `get_semantic_model_schema` | Retrieves tables, columns, measures and relationships. |
| `execute_dax_query` | Handles approved DAX query patterns using predefined dummy results. |

### 4.1 Workspace Discovery

The `list_workspaces` tool returns available workspace information, including workspace IDs, names and descriptions.

### 4.2 Semantic Model Discovery

The `list_semantic_models` tool accepts a workspace ID and returns the semantic models associated with that workspace.

### 4.3 Semantic Model Details

The `get_semantic_model_details` tool retrieves metadata such as:

- Model ID
- Model name
- Workspace ID
- Model type
- Description
- Table count
- Measure count

### 4.4 Semantic Model Schema

The `get_semantic_model_schema` tool retrieves simulated metadata, including:

- Tables
- Columns and data types
- Measures and expressions
- Table relationships
- Relationship cardinality
- Cross-filter direction

### 4.5 DAX Query Handling

The `execute_dax_query` tool accepts:

- Workspace ID
- Semantic model ID
- DAX query

The current implementation uses an exact approved-query allowlist after whitespace normalisation. It returns predefined results for approved queries and rejects unapproved queries.

It also includes basic query-length and result-row limits.

**Note:** DAX is not executed against a real Power BI semantic model in this prototype.

---

## 5. Installation and Setup

### Prerequisites

- Python 3.13 or compatible Python version.
- pip package manager.
- Git.

### Step 1: Clone the repository

```bash
git clone https://github.com/AdarshHule/powerbi-semantic-mcp.git
```

### Step 2: Navigate to the project

```bash
cd powerbi-semantic-mcp
```

### Step 3: Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### Step 4: Start testing

The individual test scripts automatically launch the MCP server through the FastMCP client.

Run the tests from the project root directory.

---

## 6. Testing

Each MCP tool has a dedicated test file.

A shared test helper manages server connection, tool discovery and invocation.

### Run individual tests

| MCP Tool | Command |
|---|---|
| Health Check | `python3 tests/test_health_check.py` |
| List Workspaces | `python3 tests/test_list_workspaces.py` |
| List Semantic Models | `python3 tests/test_list_semantic_models.py` |
| Model Details | `python3 tests/test_get_semantic_model_details.py` |
| Model Schema | `python3 tests/test_get_semantic_model_schema.py` |
| DAX Query | `python3 tests/test_execute_dax_query.py` |

### Test coverage

The current tests cover:

- MCP server connectivity.
- Tool registration and discovery.
- Valid input scenarios.
- Invalid workspace IDs.
- Unknown semantic models.
- Missing schema metadata.
- Approved DAX queries.
- Unapproved DAX queries.
- Workspace and model mismatches.
- Empty query validation.

To execute a test, run its corresponding Python file from the project root.

---

## 7. Error Handling

The tools return structured responses for successful operations and business-level failures.

### Success response

```json
{
  "status": "success",
  "data": {
    "total_count": 2
  }
}
```

### Error response

```json
{
  "status": "error",
  "error": {
    "code": "SEMANTIC_MODEL_NOT_FOUND",
    "message": "Requested semantic model does not exist."
  }
}
```

Examples of implemented error codes include:

| Error code | Description |
|---|---|
| `INVALID_WORKSPACE_ID` | Workspace ID is empty. |
| `WORKSPACE_NOT_FOUND` | Workspace does not exist. |
| `INVALID_MODEL_ID` | Model ID is empty. |
| `SEMANTIC_MODEL_NOT_FOUND` | Semantic model does not exist. |
| `SCHEMA_NOT_AVAILABLE` | Schema metadata is unavailable. |
| `INVALID_DAX_QUERY` | DAX query is empty. |
| `QUERY_NOT_ALLOWED` | Query is not in the approved list. |
| `MODEL_WORKSPACE_MISMATCH` | Model does not belong to the specified workspace. |
| `QUERY_TOO_LARGE` | Query exceeds the configured size limit. |

---

## 8. Security Considerations

Security is an important consideration for the planned Power BI integration.

The current prototype includes basic input validation, model-to-workspace validation and an approved-query allowlist.

The following production security capabilities remain to be implemented and verified:

- Microsoft Entra ID authentication.
- Delegated identity and On-Behalf-Of (OBO) authentication.
- Role-based access control (RBAC).
- User-specific Power BI permissions.
- Row-Level Security (RLS) and Object-Level Security (OLS) preservation.
- Audit logging.
- Secure credential management.
- Query execution controls and resource limits.

The current prototype must not be considered production-ready or connected to a real finance environment.

---

## 9. Current Limitations

| Area | Current implementation |
|---|---|
| Data source | Local JSON files |
| Workspace discovery | Simulated |
| Semantic model discovery | Simulated |
| Schema retrieval | Simulated |
| DAX execution | Predefined result simulation |
| Authentication | Not implemented |
| RBAC | Not implemented |
| Power BI API integration | Not implemented |
| Production deployment | Not implemented |

All financial records and query results are fictional development data.

---

## 10. Future Development

Planned development areas include:

1. Integration with Microsoft Power BI REST APIs.
2. Investigation of semantic model metadata discovery interfaces.
3. Real DAX query execution against authorised semantic models.
4. Microsoft Entra ID authentication.
5. Investigation and implementation of the approved OBO identity flow.
6. Role-based access control and permission enforcement.
7. Audit logging and improved error handling.
8. Unit and integration testing.
9. Docker-based deployment.
10. Integration with AgentOS as a Native or Imported MCP, subject to platform requirements.

---

## 11. References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [FastMCP Documentation](https://gofastmcp.com/)
- [Microsoft Power BI Developer Documentation](https://learn.microsoft.com/en-us/power-bi/developer/)
- [Microsoft Power BI Modeling MCP](https://github.com/microsoft/powerbi-modeling-mcp)
- [Microsoft Fabric MCP Repository](https://github.com/microsoft/mcp)

---

## 12. Project Status

**Current milestone:** Initial MCP server prototype completed.

The six MCP tools have been implemented and tested locally using dummy finance datasets. Individual test scripts are available for repeatable tool-level testing.

The next development phase focuses on security architecture, authentication, authorisation and integration with actual Power BI semantic models.

---

**Project:** Power BI Semantic MCP – Finance Use Case  
**Implementation:** Python and FastMCP  
**Environment:** Local Development  
**Status:** Prototype – Dummy Data Only