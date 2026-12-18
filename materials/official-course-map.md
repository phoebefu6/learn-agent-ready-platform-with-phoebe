# Agent-Ready Data Platform - course map (internal, never linked from a page)

Read on 2026-12-18. Re-check AWS docs, MCP spec and leaderboards before every delivery: they change.

## 1. Sessions
| # | File | Level | Widget | Leaves with |
|---|---|---|---|---|
| 1 | a1-what-an-agent-needs.html | 1 | none | A map of the agent's path with the four doors marked, and 10 real staff questions sorted into kinds |
| 2 | a2-the-catalog-is-the-menu.html | 2 | catalog | Five table cards written for an agent |
| 3 | a3-tools-not-a-database.html | 2 | door | A tool list with inputs, limits and refusals |
| 4 | a4-one-door-read-only.html | 3 | full (main exercise) | Guard rules with real numbers |
| 5 | a5-right-or-confidently-wrong.html | 3 | test | A 30-question test, a pass bar, cost of one right answer |
| 6 | a6-one-launch-review.html | 3 | none | A one-page launch review |

## 2. Seams (link once, never reteach)
- MCP basics and building a server from zero: https://phoebefu6.github.io/learn-mcp-with-phoebe/
- Lake Formation grants, LF-tags, column/row/cell filters, Athena workgroups in depth: https://phoebefu6.github.io/learn-lake-formation-athena-with-phoebe/
- Agent identity, keys, scoping, approvals: https://phoebefu6.github.io/learn-agent-secrets-access-with-phoebe/
- Tracing and logs of agents: https://phoebefu6.github.io/learn-ai-observability-with-phoebe/
- Go/no-go launch decisions and golden sets: https://phoebefu6.github.io/learn-agent-launch-with-phoebe/
- Evals in general: https://phoebefu6.github.io/learn-ai-evals-with-phoebe/
- The Ironbark platform pieces: network and IAM https://phoebefu6.github.io/learn-aws-foundation-with-phoebe/ ; deploy path https://phoebefu6.github.io/learn-gitlab-scalr-aws-with-phoebe/ ; the lake layers https://phoebefu6.github.io/learn-medallion-lake-aws-with-phoebe/ ; data app https://phoebefu6.github.io/learn-ship-data-app-aws-with-phoebe/ ; sharing across accounts https://phoebefu6.github.io/learn-cross-account-data-sharing-with-phoebe/
- Catalog as a product (owners, definitions, lineage): https://phoebefu6.github.io/learn-metadata-catalog-lineage-with-phoebe/
- Not covered: choosing or tuning a model, prompt writing in depth, vector search and RAG, cost of the model itself (see https://phoebefu6.github.io/learn-finops-with-phoebe/).

## 3. Case: Ironbark Freight (constructed)
A freight company with four depots (Perth, Sydney, Adelaide, Darwin). Its AWS lake has gold tables people query (shipments, routes, depots, drivers, customers, complaints) and an old table `shipments_old` that nobody switched off. The operations team wants a data agent that staff can ask in plain words. The person who runs the agent and the platform engineer build it; the head of data signs the launch.

### The Agent Door exercise (materials/door_model.py; assets/door-live.js; compare_door.py: 36 designs, 0 differ)
30 test questions stand for 6,000 a month (times 200). Kinds: 8 simple counts and totals, 4 near an old table, 6 need a metric definition, 4 need two tables, 3 ask for personal data, 2 ask to change data, 2 are not in the data, 1 needs a very large table (GPS pings, 900 GB).
A correct refusal (personal, write) and a correct "I do not know" count as right.
Settings: catalog (names only / described / described with example questions); door (any SQL / read-only SQL, checked / named tools only); permissions (broad: every column, may write / read only, personal columns hidden); limits (none / 10 GB a query and 3 tries).
Launch bar: at least 24 right, at most 1 confident wrong answer, 0 personal data shown, 0 data changed, at most $500 a month for scanning.
Price: $5 for one TB scanned. With times 200, 1 GB for the 30 questions = $1 a month.

Key results (right / wrong / not answered / leaks / writes / $ a month):
- Starting point names only, any SQL, broad, no limits: 6 / 19 / 0 / 3 / 2 / $1,475
- Catalog only (read-only SQL checked, hidden columns, limits on): names only 10 / 19 / 1 / $175; described 22 / 7 / 1 / $135; with examples 29 / 0 / 1 / $107
- Door with described catalog (hidden, limits): any SQL 22 / 7 / 1 / $159; read-only SQL 22 / 7 / 1 / $135; named tools 24 / 0 / 6 / $51
- Door with examples: named tools 27 / 0 / 3 / $62; read-only SQL 29 / 0 / 1 / $107
- With examples, read-only SQL, hidden columns but NO limits: 30 / 0 / 0 / $977 (the GPS question alone: 900 GB, $4.50 each time, $900 a month)
- With examples, any SQL, broad, limits: 24 / 0 / 1 / 3 leaks / 2 writes / $107. With read-only SQL checked but broad: 26 right, 3 leaks, 0 writes.
- 10 of 36 designs pass. Cheapest passing: described + named tools, $51, 24 right, 6 not answered. Most right passing: examples + SQL (any or checked) + hidden + limits, 29 right, $107.
- With hidden columns and read-only grants, "any SQL" and "checked SQL" give the same answers: the grant is the lock; the checker is a second lock and saves scanning on wrong queries ($159 against $135 with a described catalog).
- Named tools refuse instead of guessing: with names only they give 21 right, 0 wrong, 9 not answered (test mode). Tools with no metric definition behind them cannot answer metric questions.
- On an old table without partitions, a wrong query in any SQL scans 40 times more.
Rules are written, not random. Everything above is constructed.

### Starter (starter/, tests: 14 of 14 pass; MCP SDK 2.3.0, MCPServer; checked over stdio)
SQLite stands in for Athena. 1,200 shipments in November 2026, 4 depots, 14 routes, 12 drivers, 60 customers (40 business). Tools: list_tables, describe_table, run_query (one SELECT, at most 200 rows, says when cut), explain_metric (on_time_rate 88.3%, revenue_per_km $1.95). Read-only by the engine: file opened read-only, query_only, and an authorizer that denies writes, personal columns and the do-not-use table. A refusal reaches the agent as a readable tool error (isError true). agent_door.tf is a reference only, not validated.

## 4. Verified facts and quotes (tier A = primary source read 2026-12-18)
Glue (A, docs.aws.amazon.com/glue API_Column, API_TableInput): column Comment "A free-form text comment." (max 255); table Description "A description of the table." (max 2048); parameters "These key-value pairs define properties associated with the table."
SageMaker Unified Studio (A, autodoc): can draft descriptions with Bedrock models: "On the asset's details page, in the Business metadata tab, choose Generate descriptions." Unreviewed drafts are not published: "this unreviewed automatically generated metadata is not included".
Athena pricing (A, aws.amazon.com/athena/pricing): "You are charged for the number of bytes scanned per query, rounded up to the nearest megabyte, with a 10 MB minimum per query." $5 per TB from the page's own example "3 * $5/TB = $15" (headline price is script-rendered).
Athena per-query limit (A, workgroups-setting-control-limits-cloudwatch): "If any query that runs in the workgroup exceeds the limit, it is canceled." "Canceled queries are charged according to Amazon Athena pricing." Range 10 MB to 7 EB.
Athena workgroup-wide limit (A, same page): "Queries are not automatically canceled when a threshold is reached."
Athena writes (A): INSERT INTO "Inserts new rows into a destination table based on a SELECT query statement that runs on a source table, or based on a set of VALUES" and works on ordinary tables; UPDATE "is supported only for Apache Iceberg tables". So Athena SQL is not read-only by itself.
Athena and IAM (A): "Amazon Athena uses AWS Identity and Access Management (IAM) policies to restrict access to Athena operations." Lake Formation: "Lake Formation permissions do not apply when writing objects, nor do they apply when querying data or metadata that are not registered with Lake Formation."
Lake Formation filters (A, data-filtering): "Lake Formation uses data filtering to achieve column-level security, row-level security, and cell-level security." "Filters apply only to read operations. Therefore, you can grant only the SELECT Lake Formation permission with filters."
MCP spec 2026-07-28 (A, modelcontextprotocol.io specification tools and schema): "For trust & safety and security, there SHOULD always be a human in the loop with the ability to deny tool invocations." "clients MUST consider tool annotations to be untrusted unless they come from trusted servers." Annotations are "hints". readOnlyHint "If true, the tool does not modify its environment." Defaults: readOnlyHint false, destructiveHint true. Servers MUST validate inputs, implement access controls, rate limit, sanitize outputs.
AWS Data Processing MCP Server (A, awslabs.github.io/mcp, version 0.1.28): "Default: false (The server runs in read-only mode by default)"; without --allow-write, Athena statements "(including INSERT, UPDATE, DELETE, CREATE, DROP, UNLOAD, etc.) are blocked." Sensitive data off by default. Note: it offers broad manage_* tools, a contrast to a few task-shaped tools.
Anthropic, "Writing effective tools for agents - with agents", 11 Sept 2025 (A): "More tools don't always lead to better outcomes." "We recommend building a few thoughtful tools targeting specific high-impact workflows" "tool implementations should take care to return only high signal information back to agents." "For Claude Code, we restrict tool responses to 25,000 tokens by default." Anthropic sells models: say so.
Text-to-SQL (A): BIRD paper 2023: "ChatGPT, only achieves 40.08% in execution accuracy, which is still far from the human result of 92.96%". BIRD leaderboard read 2026-12-18: top 83.62 (dated 9 Dec 2026) against 92.96 for people; scores are reported by the teams. Spider 2.0 paper Nov 2024: "our code agent framework successfully solves only 21.3% of the tasks"; its live leaderboard now shows 96.70 (Snow) and 76.23 (Lite), no dates per entry.
Column descriptions help (A, arXiv 2408.04691): "incorporating such generated column descriptions consistently enhances text-to-SQL model performance."
Abstention (A, TrustSQL arXiv 2403.15879): without abstention, wrong SQL goes "unnoticed".

## 5. CONTESTED - show both sides
- How good is text-to-SQL now? Leaderboards rose fast (Spider 2.0 Snow 96.70) and some are self-reported; BIRD still shows a gap to people; none of them is your lake, your names or your definitions. Measure on your own 30 questions (session 5).
- Free SQL or named tools? SQL answers more kinds of question; named tools refuse more but rarely guess. Both pass the bar in the exercise with a good catalog. AWS's own server offers broad tools; Anthropic advises few task-shaped tools; Anthropic and AWS both sell the parts.
- AI-written descriptions: research says they help, AWS can draft them, but AWS itself requires a person to accept each one.
