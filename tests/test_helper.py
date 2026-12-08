
import asyncio
from fastmcp import Client


async def run_tool_tests(tool_name: str, test_cases: list):
    """Connect to the MCP server and execute test cases."""

    print("\n" + "=" * 55)
    print(f"TESTING MCP TOOL: {tool_name}")
    print("=" * 55)

    async with Client("src/server.py") as client:

        # Discover available tools
        tools = await client.list_tools()
        available_tools = [tool.name for tool in tools]

        print("\nSERVER CONNECTION: SUCCESS")

        if tool_name not in available_tools:
            print(f"\nFAIL: Tool '{tool_name}' is not registered.")
            print("Available tools:", available_tools)
            return

        print(f"TOOL DISCOVERY: SUCCESS - {tool_name}")

        # Execute each test case
        for index, test in enumerate(test_cases, start=1):

            print(f"\nTEST {index}: {test['name']}")

            try:
                result = await client.call_tool(
                    tool_name,
                    test["arguments"]
                )

                print("RESULT:")
                print(result.structured_content)

                if result.is_error:
                    print("MCP EXECUTION: FAILED")
                else:
                    print("MCP EXECUTION: COMPLETED")

            except Exception as error:
                print("TEST FAILED:")
                print(str(error))

    print("\n" + "=" * 55)
    print("TEST RUN COMPLETED")
    print("=" * 55)


def run(tool_name: str, test_cases: list):
    asyncio.run(run_tool_tests(tool_name, test_cases))
