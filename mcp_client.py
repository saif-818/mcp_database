from __future__ import annotations

import asyncio
from pathlib import Path

from mcp.client.stdio import stdio_client
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters


async def main() -> None:
    # Launch the MCP server over stdio by running your server module.
    project_root = Path(__file__).resolve().parent
    server = StdioServerParameters(
        command=str(project_root / ".venv" / "bin" / "python"),
        args=["server.py"],
        cwd=str(project_root),
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Available tools:")
            for t in tools.tools:
                print(f"- {t.name}: {t.description or ''}".rstrip())

            def _print_result(label: str, result) -> None:
                # result is a CallToolResult (content is usually a list of TextContent)
                print(f"\n{label}")
                if getattr(result, "structuredContent", None) is not None:
                    print(result.structuredContent)
                    return
                if getattr(result, "content", None):
                    for c in result.content:
                        if getattr(c, "type", None) == "text":
                            print(c.text)
                        else:
                            print(c)
                else:
                    print(result)

            _print_result("ping_db():", await session.call_tool("ping_db", {}))

            print("\n Connected to the database named:")
            _print_result("database name : ", await session.call_tool("get_database_name", {}))

            print("\nlist_tables():")
            _print_result("list_tables():", await session.call_tool("list_tables", {}))

            # Example: describe a table (change to a real table name)
            # print("\ndescribe_table('your_table'):")
            # print(await session.call_tool("describe_table", {"table_name": "your_table"}))

            # Example: query a table (change to a real table name)
            # print("\nquery_table('your_table', limit=5):")
            # print(await session.call_tool("query_table", {"table": "your_table", "limit": 5}))

            # Example: run a SELECT query
            # print("\nrun_sql('SELECT 1 as one'):")
            # print(await session.call_tool("run_sql", {"query": "SELECT 1 as one"}))


if __name__ == "__main__":
    asyncio.run(main())

