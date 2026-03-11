from fastmcp import FastMCP

from tools.health_tools import ping_db
from tools.schema_tools import describe_table, list_tables, get_database_name        
from tools.query_tools import query_table, run_sql

mcp = FastMCP("SQL MCP Server")

mcp.tool()(ping_db)
mcp.tool()(list_tables)
mcp.tool()(get_database_name)
mcp.tool()(describe_table)
mcp.tool()(query_table)
mcp.tool()(run_sql)

if __name__ == "__main__":
    mcp.run()