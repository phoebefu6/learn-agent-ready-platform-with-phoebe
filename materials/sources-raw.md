# Sources (raw) - Agent-Ready Data Platform course

Read at the original source on 2026-12-18. Every quote below is verbatim from the page as fetched that day.
"Date" = the date shown on the page (or arXiv submission history); "none shown" means the page carries no date.
Nothing here is paraphrased as a quote. Plain-English lines are ours, not the source's.

---

## 1. AWS Glue Data Catalog - descriptions, comments, parameters, AI-generated descriptions

### 1a. Column comment
- Quote: "A free-form text comment." (field `Comment`, max length 255)
- URL: https://docs.aws.amazon.com/glue/latest/webapi/API_Column.html
- Title: Column - AWS Glue Web API Reference
- Date: none shown
- Plain English: every column in the catalog can carry a short human note (up to 255 characters) - the place to tell an agent what the column means.

### 1b. Column parameters
- Quote: "These key-value pairs define properties associated with the column."
- URL: https://docs.aws.amazon.com/glue/latest/webapi/API_Column.html
- Title: Column - AWS Glue Web API Reference
- Date: none shown
- Plain English: columns can also hold free key-value tags (e.g. unit=SGD, pii=true), values up to 512,000 characters.

### 1c. Table description
- Quote: "A description of the table." (field `Description`, max length 2048)
- URL: https://docs.aws.amazon.com/glue/latest/webapi/API_TableInput.html
- Title: TableInput - AWS Glue Web API Reference
- Date: none shown
- Plain English: each table gets a description of up to 2,048 characters.

### 1d. Table parameters
- Quote: "These key-value pairs define properties associated with the table."
- URL: https://docs.aws.amazon.com/glue/latest/webapi/API_TableInput.html
- Title: TableInput - AWS Glue Web API Reference
- Date: none shown
- Plain English: tables carry key-value tags too (owner, refresh cadence, grain).

### 1e. AI-generated descriptions (SageMaker Unified Studio / SageMaker Catalog)
- Quote: "Powered by Amazon Bedrock large language models, the AI recommendations for data asset names, descriptions, and glossary terms in Amazon SageMaker Unified Studio help you to make sure that your data is comprehensible"
  (NOTE: this sentence runs past 30 words; shorten in course copy to: "the AI recommendations for data asset names, descriptions, and glossary terms" ... "help you to make sure that your data is comprehensible")
- Quote: "On the asset's details page, in the Business metadata tab, choose Generate descriptions."
- Quote: "If you don't accept or reject the generated metadata for an asset, and then you publish this asset, this unreviewed automatically generated metadata is not included"
- URL: https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/autodoc.html
- Title: Using machine learning and generative AI in Amazon SageMaker Unified Studio
- Date: none shown
- Plain English: AWS can draft table/column descriptions with Bedrock LLMs, but a human must accept each one or it is not published - a built-in review gate. Quota on the page: "BusinessDescriptionGeneration: 10K invocations/month".
- Not found: a primary AWS doc that explicitly says catalog descriptions are used to improve text-to-SQL (Amazon Q / Bedrock). Not verified; do not claim it.

---

## 2. Amazon Athena pricing and data usage controls

### 2a. Price per TB scanned and 10 MB minimum
- Quote: "You are charged for the number of bytes scanned per query, rounded up to the nearest megabyte, with a 10 MB minimum per query."
- Quote (worked example): "Price for 3 TB scanned is 3 * $5/TB = $15."
- URL: https://aws.amazon.com/athena/pricing/
- Title: Amazon Athena Pricing
- Date: none shown (footer copyright 2026)
- Plain English: Athena bills by data read, rounded up to the MB, never less than 10 MB per query; the page's own examples use $5 per TB.
- CAVEAT: the headline per-region price is rendered by a script (placeholder "{priceOf!athena/athena!Athena!Queries} per TB of data scanned") and could not be read for us-east-1 as static text. The $5/TB figure is verified only from the page's worked examples. Also: "There are no charges for Data Definition Language (DDL) statements like CREATE, ALTER, or DROP TABLE"
- Plain English: DDL is free; you pay for SELECTs that read data.

### 2b. Per-query limit (cancels the query)
- Quote: "The per-query control limit specifies the total amount of data scanned per query. If any query that runs in the workgroup exceeds the limit, it is canceled."
- Quote: "The default action is to cancel the query if it exceeds the limit. This setting cannot be changed."
- Quote: "Specify a value between 10 MB (minimum) and 7 EB (maximum)."
- Quote: "Canceled queries are charged according to Amazon Athena pricing."
- URL: https://docs.aws.amazon.com/athena/latest/ug/workgroups-setting-control-limits-cloudwatch.html
- Title: Configure per-query and per-workgroup data usage controls
- Date: none shown
- Plain English: one hard cap per workgroup per query; a runaway agent query is killed at the cap, but you still pay for what it scanned before the kill.

### 2c. Workgroup-wide limit (alerts, does NOT cancel)
- Quote: "The workgroup-wide data usage control limit specifies the total amount of data scanned for all queries that run in this workgroup during the specified time period."
- Quote: "Queries are not automatically canceled when a threshold is reached."
- Quote: "Disable the workgroup to stop any further queries from running."
- URL: same as 2b
- Title: same as 2b
- Plain English: hourly/daily budgets only send an SNS alert; to actually stop spend you must wire an action (e.g. Lambda / disable the workgroup).

---

## 3. Athena - what statements run, and who enforces read-only

### 3a. Access is enforced by IAM, not by Athena's SQL dialect
- Quote: "Amazon Athena uses AWS Identity and Access Management (IAM) policies to restrict access to Athena operations."
- URL: https://docs.aws.amazon.com/athena/latest/ug/security-iam-athena.html
- Title: Identity and access management in Athena
- Date: none shown
- Plain English: whether a role can run queries, and read which S3 data and Glue tables, is decided by IAM (S3 + Glue + Athena permissions), not by the query text.

### 3b. Lake Formation as the authorization layer
- Quote: "Lake Formation provides an authorization and governance layer on data stored in Amazon S3 or federated data catalogs."
- Quote: "Lake Formation permissions do not apply when writing objects, nor do they apply when querying data or metadata that are not registered with Lake Formation."
- Quote: "For source data and metadata that are not registered with Lake Formation, access is determined by IAM permissions policies and AWS Glue actions."
- URL: https://docs.aws.amazon.com/athena/latest/ug/security-athena-lake-formation.html
- Title: Use Athena to query data registered with AWS Lake Formation
- Date: none shown
- Plain English: LF governs reads on registered data only; writes and unregistered data fall back to IAM - so "read-only" must be designed in IAM + LF together.

### 3c. UPDATE only on Iceberg
- Quote: "Updates rows in an Apache Iceberg table. UPDATE is transactional and is supported only for Apache Iceberg tables."
- URL: https://docs.aws.amazon.com/athena/latest/ug/update-statement.html
- Title: UPDATE - Amazon Athena
- Date: none shown

### 3d. MERGE only on Iceberg
- Quote (from search snippet of the doc, page itself not opened): "MERGE INTO is transactional and is supported only for Apache Iceberg tables in Athena engine version 3."
- URL: https://docs.aws.amazon.com/athena/latest/ug/merge-into-statement.html
- Title: MERGE INTO - Amazon Athena
- Date: none shown
- STATUS: seen in search result text only; re-open the page before publishing.

### 3e. DELETE on Iceberg
- Quote: "Athena Iceberg DELETE writes Iceberg position delete files to a table."
- URL: https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg-delete.html
- Title: DELETE (Update Iceberg table data) - Amazon Athena
- Date: none shown

### 3f. CORRECTION to the brief - INSERT INTO is NOT Iceberg-only
- Quote: "Inserts new rows into a destination table based on a SELECT query statement that runs on a source table, or based on a set of VALUES"
- Quote: "Athena writes files to source data locations in Amazon S3 as a result of the INSERT command."
- URL: https://docs.aws.amazon.com/athena/latest/ug/insert-into.html
- Title: INSERT INTO - Amazon Athena
- Date: none shown
- Plain English: INSERT INTO works on ordinary (Hive-style) Parquet/ORC/JSON/CSV tables too, and CTAS can create tables. So Athena itself does NOT make an agent read-only; only IAM/LF (no s3:PutObject on data, no glue:CreateTable) or a SELECT-only tool does. The course should say "UPDATE/DELETE/MERGE are Iceberg-only; INSERT and CTAS are not".

---

## 4. Lake Formation data filters

- Quote: "Lake Formation uses data filtering to achieve column-level security, row-level security, and cell-level security."
- Quote: "Cell-level security combines row filtering and column filtering for a highly flexible permissions model."
- Quote: "Filters apply only to read operations. Therefore, you can grant only the SELECT Lake Formation permission with filters."
- Quote: "When you include or exclude specific columns and also provide a row filter expression, you are establishing cell-level security (cell filtering)."
- URL: https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html
- Title: Data filtering and cell-level security in Lake Formation
- Date: none shown
- Plain English: a data filter = a column list + a row WHERE-clause attached to a SELECT grant; the agent's role only ever sees the cells it is allowed. Row filters use PartiQL WHERE syntax. Also: "Column-level, row-level, and cell-level security take effect only when SELECT is the only data access permission that a principal has on a table."

---

## 5. MCP specification - tools, annotations, human in the loop

Latest version: **2026-07-28** (spec URLs resolve to /specification/2026-07-28/; the Versioning page under /docs/2026-07-28/ shows dateModified 2026-11-18).

### 5a. Human in the loop
- Quote: "For trust & safety and security, there SHOULD always be a human in the loop with the ability to deny tool invocations."
- Quote: "Present confirmation prompts to the user for operations, to ensure a human is in the loop"
- URL: https://modelcontextprotocol.io/specification/latest/server/tools (resolves to 2026-07-28)
- Title: Tools - Model Context Protocol
- Date: protocol revision 2026-07-28
- Plain English: the spec recommends (SHOULD, not MUST) that a person can always say no to a tool call.

### 5b. Annotations are untrusted
- Quote: "For trust & safety and security, clients MUST consider tool annotations to be untrusted unless they come from trusted servers."
- URL: same as 5a
- Plain English: a server labelling its tool "read-only" proves nothing; enforce read-only in IAM/LF.

### 5c. Server-side security duties
- Quote: "Servers MUST: Validate all tool inputs; Implement proper access controls; Rate limit tool invocations; Sanitize tool outputs" (list items, joined with semicolons)
- URL: same as 5a

### 5d. ToolAnnotations definitions (schema)
- Quote: "NOTE: all properties in `ToolAnnotations` are **hints**. They are not guaranteed to provide a faithful description of tool behavior"
- Quote: "Clients should never make tool use decisions based on `ToolAnnotations` received from untrusted servers."
- readOnlyHint: "If true, the tool does not modify its environment." Default: false
- destructiveHint: "If true, the tool may perform destructive updates to its environment. If false, the tool performs only additive updates." Default: true (meaningful only when readOnlyHint == false)
- idempotentHint: "If true, calling the tool repeatedly with the same arguments will have no additional effect on its environment." Default: false
- openWorldHint: "If true, this tool may interact with an "open world" of external entities." Default: true
- URL: https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/2026-07-28/schema.ts (read raw); rendered at https://modelcontextprotocol.io/specification/2026-07-28/schema
- Title: schema.ts (MCP 2026-07-28)
- Date: protocol revision 2026-07-28
- Plain English: the defaults are pessimistic - an unannotated tool is assumed to write and to be destructive.

---

## 6. AWS official MCP server for Athena / Glue

- Server: AWS Data Processing MCP Server (`awslabs.aws-dataprocessing-mcp-server`, repo awslabs/mcp) - covers Glue, EMR, Athena.
- Quote: "Enables write access mode, which allows mutating operations (e.g., create, update, delete resources)" (the `--allow-write` flag)
- Quote: "Default: false (The server runs in read-only mode by default)"
- Quote: "All other statements (including INSERT, UPDATE, DELETE, CREATE, DROP, UNLOAD, etc.) are blocked." (Athena queries without --allow-write)
- Quote: "Enables access to sensitive user data." / "Default: false (Access to sensitive data is restricted by default)" (the `--allow-sensitive-data-access` flag)
- Athena tools listed: manage_aws_athena_query_executions, manage_aws_athena_named_queries, manage_aws_athena_data_catalogs, manage_aws_athena_databases_and_tables, manage_aws_athena_workgroups
- Glue catalog tools listed: manage_aws_glue_databases, manage_aws_glue_tables, manage_aws_glue_partitions, manage_aws_glue_catalog, manage_aws_glue_connections (+ connection types/metadata)
- URL: https://awslabs.github.io/mcp/servers/aws-dataprocessing-mcp-server
- Title: AWS Data Processing MCP Server | Welcome to Open Source MCP Servers for AWS
- Date: none shown; page states "Current MCP server version: 0.1.28" (a third-party article pins 0.1.31 - check PyPI before pinning)
- Plain English: AWS's own server is read-only unless you add --allow-write, and blocks non-allowlisted SQL - a good contrast for the course's "narrow tools" design (5 broad manage_* tools vs a few task-shaped ones). It is still a client-side guard; pair with IAM/LF.

---

## 7. Anthropic - "Writing effective tools for agents - with agents"

- URL: https://www.anthropic.com/engineering/writing-tools-for-agents
- Title: Writing effective tools for agents - with agents (page uses an em dash; hyphen here per house style)
- Date: September 11, 2025
- Quote (fewer tools): "More tools don't always lead to better outcomes."
- Quote (fewer tools): "We recommend building a few thoughtful tools targeting specific high-impact workflows"
- Quote (namespacing): "Namespacing (grouping related tools under common prefixes) can help delineate boundaries between lots of tools"
- Quote (meaningful context): "tool implementations should take care to return only high signal information back to agents."
- Quote (token efficiency): "For Claude Code, we restrict tool responses to 25,000 tokens by default."
- Quote (evaluation): "Next, you need to measure how well Claude uses your tools by running an evaluation."
- Plain English: few task-shaped tools, prefixed names, lean high-signal outputs with a size cap, and prove it with an eval set - the backbone of sessions 4-6.

---

## 8. Text-to-SQL benchmark evidence

### 8a. BIRD paper (2023)
- Quote: "ChatGPT, only achieves 40.08% in execution accuracy, which is still far from the human result of 92.96%"
- Quote: "text-to-SQL models must feature database value comprehension in addition to semantic parsing."
- URL: https://arxiv.org/abs/2305.03111
- Title: Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs
- Date: v1 4 May 2023; v3 15 Nov 2023
- Plain English: on realistic, messy databases the 2023 best model got 40% right vs 93% for humans.

### 8b. BIRD leaderboard (live, Dec 2026)
- Figures as displayed: Human Performance (test) 92.96 (Data Engineers + DB Students); top entry 83.62, SiriusAI-SQL (Tencent Data Computing Platform Department), dated Dec 09, 2026. Execution Accuracy (EX), test set.
- URL: https://bird-bench.github.io/
- Title: BIRD-bench
- Date: entry date Dec 09, 2026
- Plain English: three years on, the best system is still about 9 points below humans - roughly 1 in 6 answers wrong. Leaderboard entries are self-submitted.

### 8c. Spider 2.0 paper (enterprise workflows)
- Quote: "based on o1-preview, our code agent framework successfully solves only 21.3% of the tasks, compared with 91.2% on Spider 1.0 and 73.0% on BIRD"
- URL: https://arxiv.org/abs/2411.07763
- Title: Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows
- Date: v1 12 Nov 2024; v2 17 Mar 2025
- Plain English: on real enterprise warehouses (huge schemas, dialects) a top model in late 2024 solved 1 task in 5.
- CAVEAT (important): the live leaderboard https://spider2-sql.github.io/ (read 2026-12-18, no per-entry dates) now shows Spider 2.0-Snow top 96.70 (Genloop's Sentinel Agent v2 Pro) and Spider 2.0-Lite top 76.23 (Tianqiong Data Agent + GLM 5.2). Do NOT say "models solve only 21%" as a current fact - say it was the 2024 paper result; Lite is still ~1 in 4 wrong.

### 8d. Schema/column descriptions improve accuracy
- Quote: "incorporating such generated column descriptions consistently enhances text-to-SQL model performance."
- Quote (fragments): "Qwen2-generated descriptions" ... "outperform manually curated gold descriptions."
- URL: https://arxiv.org/abs/2408.04691
- Title: Synthetic SQL Column Descriptions and Their Impact on Text-to-SQL Performance
- Date: v1 8 Aug 2024; v4 5 Nov 2024
- Plain English: writing (even LLM-drafted) column descriptions measurably raises SQL accuracy - the evidence for session 2's catalog work.

---

## 9. Abstention / silent wrong answers

- Quote: "the absence of abstention mechanisms can lead to incorrect SQL generation going unnoticed"
- Quote: reliability means "generating correct SQL queries for feasible questions and abstaining from generating infeasible ones."
- Quote: "a novel penalty-based scoring metric"
- URL: https://arxiv.org/abs/2403.15879
- Title: TrustSQL: Benchmarking Text-to-SQL Reliability with Penalty-Based Scoring
- Date: v1 23 Mar 2024; v6 2 Jul 2024
- Plain English: an agent that always answers will ship wrong SQL nobody notices; a trustworthy one must be allowed - and scored - to say "I can't answer that". Basis for "I don't know" cases in the test set.

---

## Could not verify

1. Athena us-east-1 headline price as static text - the price is script-rendered; $5/TB verified only from the pricing page's worked examples.
2. MERGE INTO "Iceberg-only" quote - seen in a search-result snippet of the AWS doc; page not opened. Re-open before publishing.
3. A primary AWS doc saying Glue/SageMaker catalog descriptions are used to improve text-to-SQL (Amazon Q / Bedrock). Not found.
4. A "read-only is enforced by IAM, not Athena" sentence in those words - no such single sentence; the claim is supported by combining 3a, 3b and 3f.
5. Lake Formation "How data access works" page (lf-athena-access-permissions.html) returned an empty page; not used.
6. A primary source specifically on SQL that runs but returns wrong numbers (silent errors) beyond TrustSQL's "going unnoticed" line - not found today.
7. BIRD/Spider leaderboard entries are self-reported by submitters; dates/scores verified only as displayed.
