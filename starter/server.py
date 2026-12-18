"""MCP server for the Ironbark lake: four narrow, read-only tools over door.py.
Needs the MCP Python SDK 2.x:  pip install "mcp>=2"   then   python3 server.py   (speaks MCP over stdio)."""
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
import door

def _door(f, *a):
    """A refusal goes back to the agent as a readable tool error, so it can explain or try another way."""
    try:
        return f(*a)
    except door.Refused as e:
        raise ToolError(str(e)) from None

READ = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
app = MCPServer("ironbark-lake", instructions="Answer questions about Ironbark Freight from its data lake. Read the catalog first. "
                "If no table or metric fits, say you do not know. Never guess a number.")

@app.tool(annotations=READ)
def list_tables() -> list[dict]:
    """List the tables you may use, with one line about each. Start here."""
    return door.list_tables()

@app.tool(annotations=READ)
def describe_table(table: str) -> dict:
    """Columns of one table and what they mean. Personal columns are marked hidden and cannot be read."""
    return _door(door.describe_table, table)

@app.tool(annotations=READ)
def run_query(sql: str) -> dict:
    """Run ONE read-only SELECT on the lake (SQLite syntax here, Athena in production). At most 200 rows come back."""
    return _door(door.run_query, sql)

@app.tool(annotations=READ)
def explain_metric(name: str) -> dict:
    """Agreed definition, SQL and current value of a company metric, such as on_time_rate. Use it instead of inventing a formula."""
    return _door(door.explain_metric, name)

if __name__ == "__main__":
    app.run()
