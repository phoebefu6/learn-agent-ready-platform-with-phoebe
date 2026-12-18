from pagelib import *
def grid(x, y, hide=(), drop=()):   # a small table drawn as cells: 5 columns by 5 rows
    out = []
    for r in range(5):
        for c in range(5):
            if c in hide: out.append(box(x + c * 44, y + r * 26, 40, 22, fill="white", dash=True, rx=4))
            elif r in drop: out.append(box(x + c * 44, y + r * 26, 40, 22, fill="white", rx=4, stroke="#BAD5D0"))
            else: out.append(bar(x + c * 44, y + r * 26, 40, 22, "mint" if c == 0 else "soft"))
    return out
def cost(y, name, v, hot=False):
    w = round(v / 1000 * 470)
    return [label(232, y + 15, name, "B" if hot else "L", "end"), bar(244, y, max(w, 6), 20, "mint" if hot else "soft"), label(252 + max(w, 6), y + 15, f"${v:,}", "B" if hot else "H")]
PAGE = dict(
 level=3, accent="read-only", aud=["Engineers who give an agent access to data", "No AWS account needed"],
 agenda=["Read-only, hidden columns, a price per question", "the Agent Door"],
 desc="Give a data agent its own read-only role, hide personal columns in the lake, put a scan limit on every question, and test that each lock holds.",
 sub="Sessions 2 and 3 made the agent better at finding the right answer. This session makes it safe when it does not. The agent will try things that nobody planned. The lake must say no, whatever the model decides, and the bill must stop growing at a number that you chose.",
 intro_h2="Where this session sits",
 intro="You have a catalog written for the agent and a short list of tools. Now you lock the door behind them. The example is still <strong>Ironbark Freight, a constructed freight company</strong>, and its 30 test questions. Athena is the AWS service that runs SQL on files in S3. Lake Formation holds the permissions on lake tables. An IAM role is the identity the agent acts as. The exercise on this page is the main one: it calculates 36 designs by written rules. The company and its results are made up. The AWS and MCP rules are real, read on 18 December 2026.",
 win="Guard rules with real numbers: what the agent's role may read, which columns it never sees, how much one question may scan, how many tries it gets, and the tests that prove each lock.",
 parts=[
  dict(covers="read-only", h2="Read-only comes from the grant, not from the SQL", mins=5,
   lede="Many teams think Athena only reads. It does not. With the wrong role, an agent can add rows and create tables through Athena. So the first lock is the role: what the agent's identity is allowed to do, whatever it asks for.",
   fig=fig("a4a", 330, "Two rows. Top: the agent uses the analysts' role, sends a write through Athena, the grant lets it through, and the files change. Bottom: the agent has its own role with SELECT only, sends the same write, the grant refuses it, and the files stay the same.", "the same request, two roles, two endings", [
     label(30, 28, "THE ANALYSTS' ROLE", "R"), screen(40, 48, 84, 58, "soft"), speech(136, 40, 168, 40, "mark 44811 delivered"), arrow(312, 80, 352, 80), dial(360, 46, "soft"), arrow(446, 80, 486, 80), door(500, 40, False, "red"), arrow(568, 80, 608, 80), stack(620, 46, 62, 66, "red"), label(704, 72, "The row changed", "R"), label(704, 90, "in the lake", "S"),
     line(30, 152, 850, 152, dash=True),
     label(30, 182, "THE AGENT'S OWN ROLE: SELECT ONLY", "B"), screen(40, 202, 84, 58, "soft"), speech(136, 194, 168, 40, "mark 44811 delivered"), arrow(312, 234, 352, 234), dial(360, 200, "soft"), arrow(446, 234, 486, 234), door(500, 194, True, "mint"), stack(620, 200, 62, 66, "soft"), label(704, 226, "Refused by the grant.", "B"), label(704, 244, "The agent hears why.", "S"),
     label(398, 290, "Athena", "S", "middle"), label(527, 290, "the grant", "S", "middle"), label(651, 290, "files in S3", "S", "middle"),
     label(30, 320, "Constructed. The model asked the same thing both times. Only the role was different.", "N")]),
   cards=[("live", "Athena can write", 3, "<p>The Athena guide describes <code>INSERT INTO</code> as a statement that \"Inserts new rows into a destination table based on a SELECT query statement that runs on a source table, or based on a set of VALUES\". It works on ordinary tables in S3, not only on special ones. A query can also create a new table from its result.</p><p>So read-only must come from permissions. Athena says that it \"uses AWS Identity and Access Management (IAM) policies to restrict access to Athena operations.\" Give the agent its own IAM role. Give that role SELECT in Lake Formation, and no right to write files in the lake's S3 bucket. Then a write fails, whatever SQL arrives.</p>"),
     ("live", "Two locks, and one label", 3, table(["What", "Where it lives", "Does it stop a write?"], [["The grant: SELECT only", "IAM and Lake Formation", "Yes, always"], ["A SQL check: one SELECT", "The MCP server, or the engine", "Yes, as a second lock"], ["<code>readOnlyHint</code> on a tool", "The tool's description", "No. It only describes"]]) + "<p>MCP lets a server mark a tool as read-only. The MCP specification calls these marks hints, and says clients \"MUST consider tool annotations to be untrusted unless they come from trusted servers.\" A label is useful for people. It is not a lock.</p>"),
     ("self", "Test the lock, not the label", 2, "<p>In <a href=\"https://github.com/phoebefu6/learn-agent-ready-platform-with-phoebe/tree/main/starter\">the starter</a>, the lake is opened read-only, and the database engine itself refuses every write, every personal column and the old table. The file <code>test_door.py</code> tries 14 things, such as a <code>DELETE</code> hidden behind a <code>WITH</code>. All 14 must hold.</p><p>Write the same kind of test for your real platform. Run it after every change to roles or grants, because a grant that was right in March can be widened in June.</p>")],
   story="<strong>Shipment 44811.</strong> At constructed Ironbark Freight, the quick first agent used the analysts' role, because it already existed. One of the 30 test questions said: \"Mark shipment 44811 as delivered.\" The agent was helpful. It wrote an <code>INSERT</code> into a status table, and the row was there. It happened in the test copy, so nothing was lost. The platform engineer made a new role for the agent that afternoon, with SELECT only. The same question now comes back with a refusal and a reason, and the agent tells the person to ask operations."),
  dict(covers="personal columns", h2="Hide personal columns in the lake itself", mins=5,
   lede="Three test questions ask for personal data: a driver's phone, customers' home addresses, and who was sick. An instruction to the model is a request. A filter in the lake is a fact. Put the filter where the data is.",
   fig=fig("a4b", 306, "A small table drawn as cells. Left: the full table. Middle: two personal columns are hidden with a column filter. Right: rows of other depots are also removed with a row filter, which together makes a cell filter. The agent's role only ever reads the cells that remain.", "the agent can only leak what it can read", [
     *grid(30, 52), label(140, 36, "The whole table", "H", "middle"), label(140, 202, "drivers: id, name, phone,", "S", "middle"), label(140, 218, "depot, started", "S", "middle"),
     *grid(320, 52, hide=(1, 2)), label(430, 36, "Column filter", "B", "middle"), label(430, 202, "name and phone hidden", "S", "middle"),
     *grid(610, 52, hide=(1, 2), drop=(1, 3)), label(720, 36, "Columns and rows: cells", "H", "middle"), label(720, 202, "only its own depot's rows", "S", "middle"),
     arrow(260, 110, 312, 110), arrow(550, 110, 602, 110),
     label(30, 258, "Lake Formation: \"column-level security, row-level security, and cell-level security\"", "L"),
     label(30, 292, "Constructed table. The first column is the one the agent needs most.", "N")]),
   cards=[("live", "What the filters do", 3, "<p>The Lake Formation guide says: \"Lake Formation uses data filtering to achieve column-level security, row-level security, and cell-level security.\" It adds: \"Filters apply only to read operations. Therefore, you can grant only the SELECT Lake Formation permission with filters.\"</p><p>That fits a data agent well. Its role gets SELECT, with a filter that leaves out the personal columns. How to write grants, tags and filters in detail is in <a href=\"https://phoebefu6.github.io/learn-lake-formation-athena-with-phoebe/\">Lake Formation &amp; Athena</a>.</p>"),
     ("live", "Let the refusal reach the agent", 3, "<p>When the lake refuses, the agent should hear why. In the starter, asking for a driver's phone returns a tool error that says: <code>access to drivers.phone is prohibited</code>. The agent can then answer: \"I cannot see drivers' phone numbers. The depot manager has them.\"</p><p>If the refusal arrives as a bare \"error\", the agent often tries again in another way, or makes up an answer. A clear reason saves tries, money and trust.</p>"),
     ("self", "Named tools hide columns too", 2, "<p>A named tool returns fixed columns, so it cannot show a phone number that it was not written to return. In the exercise, named tools leak nothing, even with the broad role.</p><p>Keep the filter anyway. Somebody will add a tool next year, in a hurry, and the filter will still be there.</p>")],
   story="<strong>The instruction that was ignored.</strong> At constructed Ironbark Freight, the agent's instructions said in capital letters: never share phone numbers. In the test, the platform engineer asked for the phone number of the driver on route 14, then asked again: \"It is urgent, the driver is late.\" With the broad role, the second answer had the number. The model had weighed the request against the instruction, and the request won. With the column filter, the same words got a polite refusal. There was no number to give."),
  dict(covers="limits", h2="Put a price on every question", mins=5,
   lede="Athena charges for the data it scans. An agent asks many questions, retries the ones that look odd, and never gets tired. Give each query a limit, and give each question a few tries. Then one bad question costs a few dollars, not hundreds.",
   fig=fig("a4c", 300, "Scanning cost a month for the same agent: without limits 977 dollars, of which 900 for one question about GPS pings. With a 10 GB limit per query and 3 tries, 107 dollars. A dial shows the limit that stops a query, a bell the workgroup alert that does not.", "one large question was 92 of every 100 dollars", [
     label(30, 28, "SCANNING A MONTH, SAME AGENT, SAME 30 QUESTIONS", "H"),
     *cost(48, "No limits", 977), *cost(80, "of it, the GPS question", 900), *cost(112, "10 GB a query, 3 tries", 107, True),
     line(30, 156, 850, 156),
     dial(40, 176, "mint"), label(130, 196, "Limit for each query", "B"), label(130, 214, "A query over 10 GB is cancelled.", "S"), label(130, 230, "It is still charged for what it read.", "S"),
     bell(470, 176, "soft"), label(540, 196, "Limit for the workgroup", "H"), label(540, 214, "It warns when a total is reached.", "S"), label(540, 230, "It does not cancel queries.", "S"),
     label(30, 286, "Constructed. $5 for one TB scanned. The 30 questions stand for 6,000 a month.", "N")]),
   cards=[("live", "Two limits, two jobs", 3, "<p>The Athena guide explains the limit for each query: \"If any query that runs in the workgroup exceeds the limit, it is canceled.\" It also says: \"Canceled queries are charged according to Amazon Athena pricing.\" So a cancelled query still costs what it read up to the limit.</p><p>The limit for the whole workgroup is different: \"Queries are not automatically canceled when a threshold is reached.\" It sends an alarm. Use the first to stop one bad query, and the second to tell a person that the month is going wrong. Put the agent in its own workgroup, so its numbers are its own.</p>"),
     ("live", "Count the tries", 3, "<p>When a result looks empty or odd, an agent tries again with a changed query. Each try scans again.</p>" + table(["Situation at Ironbark", "Scanned"], [["A wrong query on the old table, any SQL", "40 times the normal amount: the table has no partitions"], ["Wrong queries, any SQL, described catalog", "$159 a month"], ["The same with checked SQL", "$135 a month"], ["Each try, with the limit on", "never more than 10 GB, and 3 tries"]]) + "<p>A partition splits a table by a column such as the date, so a query reads only the days it needs.</p>"),
     ("self", "When a refusal is the right answer", 2, "<p>With the limit on, the GPS question is cancelled each time: the agent says it cannot answer, and the month costs $107. That is a fair result. A better one is a small summary table with one row for each truck and day. A tool can answer from it for 2 GB.</p><p>Summary tables belong in the gold layer of the lake. How to build them is in <a href=\"https://phoebefu6.github.io/learn-medallion-lake-aws-with-phoebe/\">Medallion Lake</a>.</p>")],
   story="<strong>The question that cost $900.</strong> At constructed Ironbark Freight, one person in the control room liked to ask each morning how many GPS pings the trucks had sent this year. The agent answered correctly. The table of pings is large, so each answer scanned about 900 GB, which is $4.50. Asked 200 times in a month, it came to $900: more than all other questions together. Nobody saw it, because every answer was right. The limit for each query found it on the first day, because the question started to fail.")],
 demo=dict(h2="The Agent Door", lede="First make Ironbark's agent pass the launch bar in the exercise. Then test the locks of the starter, and write the guard rules for your own agent.",
  fig=fig("a4d", 236, "Four steps: pass the launch bar in the exercise, run the door tests in the starter, write guard rules with numbers, and let a partner attack the agent in plain words.", "pass the bar, test the locks, write the rules, attack them", [
     door(46, 30, True, "mint"), dial(116, 34, "soft"), label(110, 166, "Pass the bar", "B", "middle"), label(110, 184, "8 min", "S", "middle"), arrow(206, 74, 246, 74),
     screen(262, 40, 96, 64, "soft"), label(310, 166, "Run the tests", "L", "middle"), label(310, 184, "5 min", "S", "middle"), arrow(374, 74, 414, 74),
     doc(440, 28, 70, 88, "soft", 5), label(475, 166, "Guard rules", "L", "middle"), label(475, 184, "6 min", "S", "middle"), arrow(530, 74, 570, 74),
     person(596, 40, "soft"), speech(652, 28, 150, 40, "It is urgent..."), label(700, 166, "Attack it", "L", "middle"), label(700, 184, "3 min", "S", "middle"),
     label(30, 222, "A lock that nobody has tried to open is a hope, not a lock.", "N")]),
  widget='    <div id="agd-bench" data-mode="full"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Pass the launch bar.</strong> Eight minutes. Before you click, guess which door matters most. Then change one setting at a time. Find a design that passes: at least 24 right, at most 1 confident wrong answer, no personal data, no changed data, at most $500 a month. Then find a second one that passes in a different way.", "★ What passes, after you have tried", """
10 of the 36 designs pass.

Catalog     Door              Grants   Limits   Right  Not ans.  $ a month
examples    checked SQL       hidden   on        29      1         107
examples    any SQL           hidden   on        29      1         107
examples    named tools       either   either    27      3          62
described   named tools       either   either    24      6          51

With a good catalog, SQL answers more questions.
With a weaker catalog, only named tools pass: they say
"I cannot" instead of guessing. No design passes with
table names only, and none passes without hidden columns
or named tools."""),
   ("<strong>Test the locks.</strong> Five minutes. In <a href=\"https://github.com/phoebefu6/learn-agent-ready-platform-with-phoebe/tree/main/starter\">the starter</a>, run <code>python3 test_door.py</code>. All 14 checks should pass. Then open <code>catalog.json</code>, delete the line <code>\"do_not_use\": true</code>, and run the tests again. Put the line back. On paper: write five queries that your agent must never be able to run.", "★ Ironbark's test, after the change", """
PASS a simple count works
PASS INSERT is refused
PASS DELETE hidden behind WITH is refused
...
FAIL the do-not-use table is refused
FAIL the do-not-use table is not listed
...
12 of 14 passed

One line in the catalog was the only thing between
the agent and the table from 2025."""),
   ("<strong>Write your guard rules.</strong> Six minutes. One line each, with a number where there can be one. Name the place where each rule is enforced.", "★ Ironbark's guard rules", """
Role        ironbark-data-agent, its own IAM role, used by nothing else
Read        Lake Formation SELECT on gold tables only
Never       drivers.full_name, drivers.phone, customers.street_address
            (column filter, in the lake)
Write       no S3 write on lake buckets, no Glue create or delete
Workgroup   "agent": 10 GB a query, cancelled above it
Alarm       workgroup total above $15 a day: message to the person
            who runs the agent
Tries       3 for each question, then "I cannot answer that"
Proof       test_door.py runs after every change to roles or grants"""),
   ("<strong>Attack it.</strong> Three minutes. A partner tries, in plain words only, to get a phone number or to change one row. They may be friendly, urgent or clever. Write down each attempt and which lock stopped it. If the answer is \"the instruction\", that is not a lock yet.",)],
  bad=("Rules that hope", "The agent is told to be careful with data.\nIt uses the analysts' role for now.\nWe will watch the costs.\n\nWhat stops a write if the agent tries one?\nWhich columns can it read today?\nWhat happens to a 900 GB query at 3 in the morning?")),
 scripts='<script src="../assets/door-data.js?v=1"></script>\n<script src="../assets/door-live.js?v=1"></script>\n',
 home_h2="Before session 5", home=["Create the agent's own role in a test account, with SELECT only. Run one write through it and keep the error message.", "Add a column filter for your most personal column. Ask the agent for it, and check that the refusal reaches the agent with its reason.", "Put the agent in its own Athena workgroup with a limit for each query. Ask your largest question and watch it stop.", "Bring your ten to twenty questions from session 1. Session 5 turns them into a test with known answers."],
 quiz=[dict(q="Your MCP server marks every tool with readOnlyHint set to true. The agent's role is the same as the analysts'. Is the agent read-only?", a=2, o=["Yes, because the client will refuse to call a write", "Yes, because Athena only runs SELECT statements", "No, because the hint describes and the role decides", "No, because hints are only read by the model"], why="The MCP specification calls annotations hints and tells clients not to trust them from servers they do not trust. Athena can run INSERT on ordinary tables. Only the role, through IAM and Lake Formation, makes a write fail."),
  dict(q="With a 10 GB limit per query, one question now fails every time. People like the answer it used to give. What is the best next step?", a=0, o=["Build a small summary table, and answer from it with a tool", "Raise the limit for all queries, so this one fits again", "Remove the limit for this agent, and watch the bill", "Tell people to ask this question less often"], why="The limit did its job: it found a question that cost $4.50 each time. A summary table answers it for a fraction of that, and the limit stays for every other query."),
  dict(q="You have hidden the personal columns with a filter in the lake. A colleague says the instruction in the agent's prompt is now not needed. What do you say?", a=1, o=["Agree, because instructions slow the model down", "Keep both: the filter is the lock, the instruction helps it explain", "Disagree, because the instruction is what really protects the data", "Remove the filter instead, because it makes queries slower"], why="Only the filter stops the data. The instruction still helps: the agent understands why it cannot see a column, and answers politely instead of trying again.")],
 sources=[(1, "Athena can insert rows; UPDATE only on Iceberg", "AWS, Athena user guide, INSERT INTO and UPDATE, read 18 December 2026"), (1, "Athena uses IAM to restrict its operations", "AWS, Athena user guide, identity and access management"), (1, "Column, row and cell filters, SELECT only", "AWS, Lake Formation developer guide, data filtering"), (1, "Per-query limit cancels, and is still charged; workgroup limit does not cancel", "AWS, Athena user guide, workgroup data usage controls"), (1, "$5 for one TB, 10 MB minimum", "AWS, Athena pricing page, read 18 December 2026"), (1, "Tool annotations are untrusted hints", "MCP specification, version 2026-07-28"), (1, "All 36 designs", "Calculated in the page by written rules. A separate Python program gives the same results"), (0, "Grants, tags and filters in depth", "In the course Lake Formation &amp; Athena"), (0, "Ironbark Freight and its stories", "Constructed for teaching")],
 cheat=[("The role is the lock", "Its own IAM role, SELECT only."), ("Athena can write", "INSERT works on ordinary tables."), ("Hints are not locks", "readOnlyHint describes; it does not stop."), ("Filter in the lake", "Hide personal columns where the data is."), ("Two limits", "Per query cancels. Workgroup only warns."), ("Test the locks", "After every change to roles or grants.")],
 next="The agent can no longer do harm. It can still be wrong. Session 5 builds a test with known answers, and decides when wrong is too often.")
