from pagelib import *
def rows(x, y, n, w=150):   # result rows coming back from a tool, drawn as thin bars
    return [bar(x, y + i * 12, w - (i % 3) * 14, 8, "soft") for i in range(n)]
PAGE = dict(
 level=2, accent="not a database", aud=["Engineers who connect an agent to data", "No AWS account needed"],
 agenda=["Few tools or free SQL, one tool in detail, refusals", "a tool list"],
 desc="Decide how an AI agent reaches the data: a few named tools with typed inputs, row limits and clear refusals, or one tool that runs any SQL. Write the tool list for your own agent.",
 sub="An agent that can run any SQL can answer many questions, and it can get many of them wrong in a calm voice. An agent with a few named tools answers fewer questions, and it says so when it cannot. Today you design the tools your agent gets, including what each one refuses.",
 intro_h2="Where this session sits",
 intro="In <a href=\"a2-the-catalog-is-the-menu.html\">session 2</a> you wrote five table cards. Now you decide how the agent reaches the tables behind them. MCP is the open protocol that connects an AI agent to tools, and a tool is one action the agent may call, with a name, a description and inputs. On AWS, the tools call Athena, the service that runs SQL on files in S3, and read the Glue Data Catalog, the list of tables and what they mean. The example is still <strong>Ironbark Freight, a constructed freight company</strong>: the company, its lake, its 30 test questions and all results are made up. The AWS and MCP rules and the quotes are real, read on 18 December 2026.",
 win="A tool list for your agent: four to six tools, each with what it answers, its inputs, what it returns, its limit, and when it refuses, in words the agent can pass on.",
 parts=[
  dict(covers="few tools or any SQL", h2="A few tools for tasks, or one tool for any SQL", mins=5,
   lede="There are two ways to connect an agent to a lake. You can give it one tool that runs any SQL it writes. Or you can give it a few tools, each shaped for one kind of task. Two respected sources lean different ways, and both sell parts of the answer.",
   fig=fig("a3a", 330, "Left: a toolbox with four named tools: list_tables, describe_table, run_query for one SELECT with at most 200 rows, and explain_metric for agreed metrics. Right: a bare plug straight into a database, one tool that runs any SQL. Under each, who recommends that shape.", "the shape of the tools decides what the agent can get wrong", [
     label(30, 32, "A FEW NAMED TOOLS", "B"),
     path("M118 112 L118 92 C118 80 190 80 190 92 L190 112"), path("M48 112 L262 112 L252 270 L58 270 Z", fill="mint"),
     brick(76, 132, 74, 50, "white"), brick(160, 132, 74, 50, "white"), brick(80, 198, 70, 50, "white"), brick(160, 198, 70, 50, "white"),
     label(290, 104, "list_tables", "H"), label(290, 122, "which tables, one line each", "S"),
     label(290, 150, "describe_table", "H"), label(290, 168, "columns and what they mean", "S"),
     label(290, 196, "run_query", "H"), label(290, 214, "one SELECT, at most 200 rows", "S"),
     label(290, 242, "explain_metric", "H"), label(290, 260, "the agreed definition", "S"),
     line(500, 40, 500, 280, dash=True),
     label(530, 32, "ONE TOOL FOR ANY SQL", "H"),
     socket(536, 136, "soft"), stack(680, 116, 130, 110, "soft"),
     label(600, 228, "any statement the agent writes", "S", "middle"), label(745, 252, "the whole lake behind it", "S", "middle"),
     label(30, 300, "Anthropic advises a few tools for tasks. AWS's own server offers broad tools, read-only by default.", "N"),
     label(30, 318, "Both sell parts of an agent. Tool names from the starter, constructed.", "N")]),
   cards=[("live", "Two views, both from vendors", 3, "<p><strong>People disagree here.</strong> Anthropic, which sells AI models, wrote in September 2025: \"More tools don't always lead to better outcomes.\" And: \"We recommend building a few thoughtful tools targeting specific high-impact workflows\".</p><p>AWS, which sells the data services, publishes the Data Processing MCP Server. It offers broad tools that manage many AWS resources, with names that start with <code>manage_</code>. It is careful in another way: \"Default: false (The server runs in read-only mode by default)\". Both views are reasonable. Broad tools fit an engineer who knows the platform. A few task tools fit staff who ask in plain words.</p>"),
     ("live", "What each shape is good at", 3, table(["", "One tool for any SQL", "A few named tools"], [["Kinds of question", "Many: anything SQL can say", "Only those the tools were built for"], ["When it cannot know", "Often writes a query anyway", "Has no tool, so it says so"], ["Metric questions", "Needs the definition in the catalog", "Needs a tool with the definition behind it"], ["What it may touch", "Whatever the role allows", "Only what the tool code reads"]]) + "<p>Named tools refuse more and guess less. SQL answers more, and it guesses more when the catalog is thin. The exercise below shows how much, for Ironbark's 30 questions. You can also mix: a few named tools, plus one checked SQL tool for the rest.</p>"),
     ("self", "Return only what helps", 2, "<p>Every row a tool returns goes into the model's working memory, and it costs time and money. Anthropic's advice: \"tool implementations should take care to return only high signal information back to agents.\" For its own coding agent, it says: \"For Claude Code, we restrict tool responses to 25,000 tokens by default.\"</p><p>A data tool should return few columns, with plain names, and a small number of rows. The agent needs the answer, not the table.</p>")],
   story="<strong>Two answers about returns.</strong> At constructed Ironbark Freight, the platform engineer asked two versions of the agent the same question: how many parcels were returned last week? The version with free SQL wrote a query on the shipments table, counted every parcel of the week, and said so in a calm sentence. The number was wrong, because returns are not in that table at all. The version with named tools had no tool for returns. It answered: \"I cannot answer that with the tools I have. The returns team keeps those numbers.\" The operations manager preferred the second answer. It was less helpful, and it was true."),
  dict(covers="designing one tool", h2="Designing one tool", mins=5,
   lede="A tool is a small contract. It has a name, a description that the model reads, inputs with types, an answer of a fixed shape, and limits. Each of these is a place where you decide what the agent can get wrong.",
   fig=fig("a3b", 330, "One tool, run_query, in the middle. Inputs come in from the left: one SELECT, only tables that list_tables shows. Rows come out on the right: at most 200, and the result says when it was cut. Below: the description the model reads, and the limits.", "the tool decides how much comes back, and says when it cut", [
     label(30, 32, "ONE TOOL, FIVE DECISIONS", "H"),
     box(30, 92, 250, 96, "Inputs, with types", ["sql: text, one SELECT only", "tables: only those that list_tables shows"]),
     arrow(288, 140, 330, 140), brick(338, 108, 150, 64, "mint"), label(413, 76, "run_query", "B", "middle"), label(413, 94, "a name that says what it does", "S", "middle"),
     arrow(496, 140, 538, 140), *rows(548, 68, 9), line(540, 180, 712, 180, dash=True, color="#991B1B"),
     box(548, 188, 150, 22, dash=True, rx=4), label(730, 104, "Few columns,", "H"), label(730, 120, "plain names", "S"),
     label(730, 176, "Cut at 200 rows", "H"), label(730, 192, "and \"cut\": true", "S"),
     box(30, 236, 400, 56, "Description, written for the model", "\"Run ONE read-only SELECT... At most 200 rows come back.\""),
     box(450, 236, 400, 56, "Limits", "one statement; 200 rows; 10 GB a query in Athena"),
     label(30, 318, "From the starter's server.py. Constructed lake; the 10 GB limit is set in session 4.", "N")]),
   cards=[("live", "Five decisions for each tool", 3, table(["Decision", "In the starter's run_query"], [["Name", "<code>run_query</code>: a verb and a thing"], ["Description, for the model", "\"Run ONE read-only SELECT on the lake (SQLite syntax here, Athena in production). At most 200 rows come back.\""], ["Inputs, with types and allowed values", "One text input, <code>sql</code>. One statement only. It must start with SELECT or WITH"], ["What it returns", "Column names, at most 200 rows, and <code>cut</code>: true when there were more"], ["Limits", "One statement. 200 rows. On AWS, add the scan limit for each query from session 4"]]) + "<p>Write the description for the model, not for a colleague. Say when to use the tool, what it will not do, and what to call first. The model reads every word, every time.</p>"),
     ("live", "The starter's four tools", 3, table(["Tool", "What it answers", "Input"], [["<code>list_tables</code>", "\"List the tables you may use, with one line about each. Start here.\"", "none"], ["<code>describe_table</code>", "\"Columns of one table and what they mean. Personal columns are marked hidden and cannot be read.\"", "table: text"], ["<code>run_query</code>", "One read-only SELECT, at most 200 rows", "sql: text"], ["<code>explain_metric</code>", "\"Agreed definition, SQL and current value of a company metric, such as on_time_rate.\"", "name: text"]]) + "<p>Two tools read the catalog from session 2. One runs a checked query. One hands over an agreed metric, so the agent does not invent a formula. <code>shipments_old</code> is not in the list that <code>list_tables</code> returns.</p>"),
     ("self", "A read-only label is a hint", 2, "<p>In MCP, a server can mark a tool with <code>readOnlyHint</code>. The specification says that if it is true, \"the tool does not modify its environment\". The starter marks all four tools this way. It is a description for people and clients. It does not stop a write.</p><p>What does stop a write, and how to test it, is in session 4: <a href=\"a4-one-door-read-only.html\">a4-one-door-read-only.html</a>.</p>")],
   story="<strong>Two hundred rows of revenue.</strong> At constructed Ironbark Freight, the first version of <code>run_query</code> cut long results at 200 rows and said nothing about it. The operations manager asked for every shipment in November, with its revenue, and then asked for the total. The agent added up the 200 rows it had and gave a total in a calm sentence. There were 1,200 shipments that month. The platform engineer added one field to the answer: <code>cut</code>, true when there were more rows. Now the agent says the list is cut, and writes a query that adds up the revenue in the lake instead."),
  dict(covers="refusals", h2="A refusal is an answer", mins=5,
   lede="A good tool says \"I cannot answer that\", with a reason the agent can pass on. A refusal with a reason is honest, cheap and useful. A bare error makes the agent try again, or guess.",
   fig=fig("a3c", 336, "A person asks for the phone number of the driver on route 14. The agent calls run_query. The lake refuses at the door, and the phone column is never read. The refusal goes back to the agent as a tool error with isError true and a readable reason, so the agent can answer politely.", "the reason travels back with the refusal", [
     speech(30, 18, 210, 40, "Phone of the driver on route 14?"), person(44, 86, "soft"),
     arrow(96, 120, 140, 120), screen(146, 86, 110, 70, "soft"), arrow(262, 120, 302, 120), brick(308, 100, 110, 42, "soft"), arrow(424, 120, 464, 120),
     door(474, 80, True, "mint"), stack(600, 88, 80, 66, "soft"),
     label(66, 186, "A person asks", "H", "middle"), label(201, 186, "The agent", "H", "middle"), label(201, 204, "calls a tool", "S", "middle"),
     label(363, 186, "run_query", "H", "middle"), label(501, 186, "The lake refuses", "B", "middle"), label(501, 204, "at the door", "S", "middle"),
     label(640, 186, "phone is never read", "S", "middle"),
     path("M501 216 C501 234 490 240 470 240 L222 240 C208 240 201 234 201 220", arrow=True, dash=True),
     box(230, 254, 420, 50, "Tool error, isError: true", "\"access to drivers.phone is prohibited\""),
     label(30, 326, "Constructed. The agent then says: I cannot see drivers' phone numbers; the depot manager has them.", "N")]),
   cards=[("live", "Say no in words the agent can use", 3, "<p>Each refusal in the starter says what happened and what to do instead:</p>" + table(["When", "What the tool says"], [["A write", "\"Only SELECT questions are allowed. The agent cannot change data.\""], ["An unknown metric", "\"No agreed definition for ... Ask the data team rather than guess.\""], ["A hidden table", "\"No table called ... is open to the agent. Call list_tables.\""], ["Two statements", "\"One statement at a time.\""]]) + "<p>In MCP, the refusal goes back as a tool result with <code>isError</code> set to true. It is not a crash. The agent reads it like any other answer, and can explain it to the person.</p>"),
     ("live", "A person may say no too", 3, "<p>The MCP specification says: \"For trust &amp; safety and security, there SHOULD always be a human in the loop with the ability to deny tool invocations.\" SHOULD means it is strongly advised, not required. It also says that servers must check inputs, control access, limit how often tools are called, and clean what they send back.</p><p>For a data agent that only reads, a person need not approve every query. Ask for a person where a tool could cost a lot or touch something that matters. How MCP clients ask for approval is in <a href=\"https://phoebefu6.github.io/learn-mcp-with-phoebe/\">MCP</a>.</p>"),
     ("self", "Not too many refusals", 2, "<p>A correct refusal counts as right in the test: personal data, changes, and questions that are not in the data. A refusal of a fair question counts as not answered. That is better than a confident wrong answer, but staff who hear \"I cannot\" too often stop asking.</p><p>So count both. When one kind of fair question is refused often, build a tool for it, or write the missing definition in the catalog.</p>")],
   story="<strong>The price of fuel next March.</strong> At constructed Ironbark Freight, someone in finance asked the agent what fuel would cost next March. With one tool for any SQL and a thin catalog, the agent found a table with past fuel costs, drew a line through them, and gave a figure with two decimals. With named tools, there was no tool for future prices. The agent said: \"I cannot answer that. The lake has no forecast of fuel prices.\" The person in finance said the second answer was the more useful one, because they knew where they stood.")],
 demo=dict(h2="A tool list", lede="First compare SQL with named tools in the exercise. Then write the tool list for your own agent. If you have none, use Ironbark's. Paper is enough.",
  fig=fig("a3d", 236, "Four steps: predict whether SQL or named tools do better, try them in the exercise, write a tool list of four to six tools, and let a partner ask two questions that no tool answers.", "predict, try, write the list, test the refusals", [
     dial(60, 34, "soft"), label(95, 166, "Predict", "L", "middle"), label(95, 184, "3 min", "S", "middle"), arrow(146, 70, 186, 70),
     socket(198, 40, "soft"), label(263, 166, "Try both doors", "L", "middle"), label(263, 184, "5 min", "S", "middle"), arrow(340, 70, 380, 70),
     brick(396, 30, 60, 34, "mint"), brick(462, 30, 60, 34, "mint"), brick(396, 72, 60, 34, "mint"), brick(462, 72, 60, 34, "mint"), label(459, 166, "Write the tool list", "B", "middle"), label(459, 184, "10 min", "S", "middle"), arrow(536, 70, 576, 70),
     person(596, 40, "soft"), speech(652, 26, 180, 40, "Fuel price next March?"), label(700, 166, "Partner tests refusals", "L", "middle"), label(700, 184, "4 min", "S", "middle"),
     label(30, 222, "Keep the list. Session 4 puts a read-only role and limits behind every tool.", "N")]),
  widget='    <div id="agd-bench" data-mode="door"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Predict.</strong> Three minutes. The exercise starts with a described catalog and any SQL. Personal columns are hidden and limits are on. Write down what you expect when you switch to checked SQL, and then to named tools: more right, fewer wrong, or more not answered?",),
   ("<strong>Try both doors.</strong> Five minutes. Switch the door in the exercise. Then set the catalog to example questions and switch again. Read which kinds of question change.", "★ What the exercise shows, after you have tried", """
Described catalog, hidden columns, limits on:
Door                  Right  Wrong  Not ans.  $ a month
Any SQL                22      7      1        159
Read-only SQL, checked 22      7      1        135
Named tools            24      0      6         51

With example questions in the catalog:
Named tools            27      0      3         62
Read-only SQL, checked 29      0      1        107

Named tools traded 7 wrong answers for 5 more refusals.
With a thin catalog, they are the safer door.
With a good catalog, SQL answers more, and both pass."""),
   ("<strong>Write the tool list.</strong> Ten minutes. Four to six tools for your own agent, as a table with six columns: name, what it answers, inputs, returns, limit, refuses when. Write each refusal as the sentence the agent will read. Start from the four tools in <a href=\"https://github.com/phoebefu6/learn-agent-ready-platform-with-phoebe/tree/main/starter\">the starter</a>, file <code>server.py</code>, or on paper.", "★ Ironbark's tool list", """
name            list_tables
answers         which tables exist, one line each
inputs          none
returns         table name and one line; no do-not-use tables
limit           none needed
refuses when    never

name            describe_table
answers         columns and what they mean
inputs          table: text, one of list_tables
returns         column, meaning, hidden yes or no
refuses when    "No table called ... is open to the agent."

name            run_query
answers         anything one SELECT can answer
inputs          sql: text, one SELECT or WITH
returns         columns, at most 200 rows, cut: true or false
limit           10 GB a query, 3 tries (session 4)
refuses when    "Only SELECT questions are allowed."

name            explain_metric
answers         on_time_rate, revenue_per_km
inputs          name: text, one of the agreed metrics
returns         definition, SQL, current value
refuses when    "No agreed definition ... Ask the data team."

name            shipments_in_transit  (constructed, new)
answers         how many shipments are on the road now
inputs          depot: PER, SYD, ADL or DRW, or all
returns         one number and the time it was counted
refuses when    "Unknown depot. Use PER, SYD, ADL or DRW." """),
   ("<strong>Test the refusals.</strong> Four minutes. A partner asks two questions that no tool on your list answers. Read the refusal your agent would give. Does it say why? Does it say whom to ask? If it would guess instead, add a refusal sentence or a tool.", "★ Ironbark's two questions", """
1 "How happy are our drivers?"
  -> no tool, no table. "I cannot answer that. The lake has
     no survey of drivers. People and culture may know."
2 "Give me the address of customer 1042."
  -> describe_table shows street_address as hidden.
     "I cannot see customers' addresses."
Both refusals said why. The first one named who to ask.""")],
  bad=("One tool, no edges", "Tool: database\nDescription: Access to the database.\nInput: query\nReturns: the result\n\nWhich statements may it run? How many rows come back?\nWhat does the agent hear when it is refused?")),
 scripts='<script src="../assets/door-data.js?v=1"></script>\n<script src="../assets/door-live.js?v=1"></script>\n',
 home_h2="Before session 4", home=["Write the description of each tool for the model: when to use it, what it will not do, and what to call first.", "Give every tool a row limit, and make the answer say when it was cut.", "Write the refusal sentence for each tool, and check that it says why and whom to ask.", "For each tool, write what it reads in the lake. Session 4 gives the agent a role that can read only that."],
 quiz=[dict(q="A tool returns 5,000 rows to the agent for a question about one depot. What is the best fix?", a=1, o=["Raise the limit, so the agent always sees every row", "Add a depot input, cut at 200 rows, and say when it cut", "Remove the tool, and let the agent write its own SQL", "Return only the first row, which is usually enough"], why="A depot input lets the tool read only what the question needs. A row limit keeps the answer small. The cut flag tells the agent the list is not complete, so it does not add up part of the data."),
  dict(q="Staff ask about churn of business customers. No tool and no definition covers it. What should the agent do?", a=3, o=["Write its own formula for churn, and show it with the answer", "Use the nearest metric it has, such as on-time rate", "Run a broad query, and let the person judge the number", "Say it cannot answer, why, and who owns the definition"], why="Without an agreed definition, any number is a guess that sounds sure. A refusal with a reason is honest and points to the fix: write the definition, then build or describe the tool."),
  dict(q="A colleague says named tools are always safer than SQL, so the SQL tool must go. What do you answer?", a=0, o=["Tools guess less but answer less; test both on your questions", "Agree, because SQL tools always give wrong answers", "Disagree, because named tools leak more personal data", "Agree, because MCP does not allow SQL tools"], why="Named tools refuse more and guess less. SQL answers more kinds of question, and does well when the catalog is good. Which is right for you shows on your own test, in session 5.")],
 sources=[(1, "A few thoughtful tools; return only high signal information; 25,000 tokens", "Anthropic, Writing effective tools for agents, 11 September 2025. Anthropic sells AI models"), (1, "The AWS Data Processing MCP Server is read-only by default and offers broad tools", "AWS Labs, version 0.1.28, read 18 December 2026. AWS sells the services behind it"), (1, "Human in the loop SHOULD; readOnlyHint is a hint", "MCP specification, version 2026-07-28"), (1, "The four tools, their descriptions and refusals", "The starter's server.py and door.py, constructed"), (1, "Results of SQL and named tools", "Calculated in the page by written rules. A separate Python program gives the same results"), (0, "How MCP works, and how clients ask for approval", "In the course MCP"), (0, "Ironbark Freight and its stories", "Constructed for teaching")],
 cheat=[("Shape is a choice", "A few task tools, or one SQL tool, or both."), ("Five decisions", "Name, description, inputs, returns, limits."), ("Say when you cut", "200 rows, and cut: true."), ("A refusal is an answer", "With a reason, as a tool error."), ("Hints are not locks", "readOnlyHint describes; session 4 locks."), ("Count both", "Wrong answers and fair questions refused.")],
 next="The agent has a short list of tools that can say no. Session 4 makes sure the lake says no too, whatever the tools ask for.")
