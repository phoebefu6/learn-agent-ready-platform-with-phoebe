> 📚 Part of **[Learn with Phoebe](https://phoebefu6.github.io/learn-with-phoebe/)**, free hands-on courses on data and AI.

# Agent-Ready Data Platform

Six hands-on sessions, 45 minutes each, for data and platform engineers and their leads. Let an AI agent answer staff questions from an AWS data lake: right answers, no personal data, no writes, and a capped bill. No AWS account needed.

**Start here:** https://phoebefu6.github.io/learn-agent-ready-platform-with-phoebe/

| Session | You leave with |
|---|---|
| 1. What an agent needs from a platform | A map of the agent's path, with the four doors marked |
| 2. The catalog is the agent's menu | Five table cards written for an agent |
| 3. Tools, not a database | A tool list with inputs, limits and refusals |
| 4. One door, read-only | Guard rules with real numbers |
| 5. Right answer, or a confident wrong one | A 30-question test and a pass bar |
| 6. The whole platform, one launch review | A one-page launch review |

## The starter

[`starter/`](starter/) is a small MCP server with four read-only tools over a local copy of the constructed Ironbark Freight lake. SQLite stands in for Athena, and the database engine itself refuses writes and personal columns. Run `python3 make_lake.py` and `python3 test_door.py`; see [`starter/README.md`](starter/README.md).

## What is real

Ironbark Freight, its lake, its questions and every result are constructed. AWS rules, the MCP specification and quotes were read at the original source on 18 December 2026. They change, so check them again before you build.

By Phoebe Fu
