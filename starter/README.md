# Starter: the Ironbark agent door

A small MCP server that lets an AI agent ask questions of a local copy of the constructed Ironbark Freight lake. SQLite stands in for Athena, so you need no AWS account.

| File | What it is |
|---|---|
| `make_lake.py` | Builds `ironbark.db`, the local lake. Run it again to start fresh |
| `catalog.json` | What the agent reads: table descriptions, column meanings, examples, hidden columns, metric definitions |
| `door.py` | The four tools as plain Python functions. Read-only is enforced by the database engine |
| `server.py` | The MCP server around `door.py` |
| `test_door.py` | Checks that the door holds: no writes, no personal columns, no old tables |
| `agent_door.tf` | Reference only: the same setup on AWS (Glue, IAM, Athena, Lake Formation) |

## Run it

```bash
python3 make_lake.py
python3 test_door.py
```

The tests need nothing but Python 3.10 or newer. To run the MCP server itself:

```bash
pip install "mcp>=2"
python3 server.py
```

It speaks MCP over standard input and output. Add it to an MCP client such as Claude Desktop as a local server with the command `python3 /full/path/to/server.py`.

## Things to try

- Ask the agent "What was our on-time rate?" and check that it uses `explain_metric`.
- Ask for a driver's phone number. The query is refused by the lake, and the agent gets the reason.
- Remove `"do_not_use": true` from `shipments_old` in `catalog.json`, run the tests again, and see which check fails.

Constructed data for teaching. By Phoebe Fu
