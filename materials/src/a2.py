from pagelib import *
def field(x, y, head, sub, hot=False):   # one field of a good table card
    return box(x, y, 186, 52, head, sub, fill="mint" if hot else "white")
def kbar(y, name, v, hot=False):
    w = round(v / 30 * 220)
    return [label(598, y + 15, name, "L", "end"), bar(610, y, max(w, 6), 20, "red" if hot else "soft"), label(618 + max(w, 6), y + 15, str(v), "R" if hot else "H")]
PAGE = dict(
 level=2, accent="the agent's menu", aud=["Data and platform engineers, and their leads", "No AWS account needed"],
 agenda=["What the agent reads, what a card holds, who keeps it", "five table cards"],
 desc="Write the table descriptions an AI agent reads before it writes SQL: what one row is, which table to use, what not to use and why, units, personal columns, agreed metrics and example questions.",
 sub="The agent knows your tables only through the catalog. If the catalog has names and nothing else, the agent guesses, and its guesses sound sure. Today you write five table cards that tell an agent what each table means, and you check them by letting a partner answer questions from the cards alone.",
 intro_h2="Where this session sits",
 intro="In <a href=\"a1-what-an-agent-needs.html\">session 1</a> you drew the path of a question and marked four doors. This session opens the first door: what the agent reads. On AWS that is the <strong>Glue Data Catalog</strong>, the list of tables in the lake and what they mean. Athena, the service that runs SQL on files in S3, reads the same list. The agent reaches it through MCP, the open protocol that connects an AI agent to tools; a tool is one action the agent may call. The example is still <strong>Ironbark Freight, a constructed freight company</strong>: the company, its lake, its 30 test questions and all results are made up. The AWS rules and quotes are real, read on 18 December 2026.",
 win="Five table cards written for an agent: what one row is, when to use the table and when not, units, personal columns, one agreed metric, and example questions with the right table.",
 parts=[
  dict(covers="what the agent reads", h2="The agent reads the catalog, and nothing else", mins=5,
   lede="Before the agent writes one line of SQL, it asks which tables exist and what they mean. The answer comes from three places in the Glue Data Catalog. Whatever you leave empty there, the agent fills in by guessing.",
   fig=fig("a2a", 300, "An agent, drawn as a screen with a question, reads one catalog card. The card has three places to write: the table description, up to 2048 characters; a comment for each column, up to 255 characters; and parameters, which are key and value pairs. Below: with names only, the agent reads a list of words.", "the card is all the agent knows about a table", [
     speech(36, 22, 172, 40, "Which table has shipments?"), screen(40, 80, 120, 80, "soft"), label(100, 190, "The agent", "H", "middle"), label(100, 208, "reads before it writes SQL", "S", "middle"),
     arrow(268, 120, 168, 120), doc(276, 40, 140, 170, "mint", 9), label(346, 234, "One catalog card", "B", "middle"),
     line(422, 56, 446, 56, dash=True), label(456, 52, "Table Description", "B"), label(456, 70, "\"A description of the table.\" Up to 2048 characters", "S"),
     line(422, 122, 446, 122, dash=True), label(456, 118, "Column Comment, one for each column", "H"), label(456, 136, "\"A free-form text comment.\" Up to 255 characters", "S"),
     line(422, 188, 446, 188, dash=True), label(456, 184, "Parameters", "H"), label(456, 202, "\"These key-value pairs define properties associated", "S"), label(456, 218, "with the table.\"", "S"),
     line(30, 252, 850, 252, dash=True),
     label(30, 280, "Names only: the agent reads shipments, shipments_old, routes, drivers... and guesses the rest. Quotes: AWS Glue API, 2026.", "N")]),
   cards=[("live", "Three places to write", 3, table(["Field in Glue", "What AWS says", "Size", "Use it for"], [["Table Description", "\"A description of the table.\"", "up to 2048 characters", "What one row is, when to use the table, when not"], ["Column Comment", "\"A free-form text comment.\"", "up to 255 characters", "Meaning, unit, time zone, allowed values"], ["Parameters", "\"These key-value pairs define properties associated with the table.\"", "key and value", "Flags a program can read, such as an owner or do-not-use"]]) + "<p>2048 characters is about 300 words. That is plenty for one table. A column comment of 255 characters fits one or two plain sentences. Write in the words your staff use, because the agent has to match their question to your card.</p>"),
     ("live", "A name alone is not enough", 3, "<p>You saw in <a href=\"a1-what-an-agent-needs.html\">session 1</a> how the agent picked <code>shipments_old</code>, because its name looked as good as <code>shipments</code>. The same thing happens inside tables. A column called <code>status</code> could hold any words. A column called <code>revenue</code> could be with or without tax, in any currency.</p><p>People in your team know these things from habit. The agent has no habits. It has only the card. If the card is empty, the agent makes the most likely guess, and the answer comes back in a calm, complete sentence.</p>"),
     ("self", "Where the agent finds the card", 2, "<p>The agent does not open the Glue console. A tool reads the catalog and hands the text to the agent. In the starter, the tool <code>list_tables</code> returns each table with one line about it, and <code>describe_table</code> returns the columns and their meaning. Session 3 designs these tools.</p><p>So the card has two readers: the people on your team, and every agent that uses your lake. Write it once, in the catalog, and both read the same words.</p>")],
   story="<strong>The open complaints.</strong> At constructed Ironbark Freight, the customer team asked the agent how many complaints were open. The catalog had the name <code>complaints</code> and nothing more. The agent counted every row and gave the total, in a calm sentence. The number was far too high. Nobody had written down that a complaint is open while its <code>closed</code> date is empty. The platform engineer wrote that one sentence into the table description. The next answer was right, and it took the agent one query, not three."),
  dict(covers="a good card", h2="What a good card holds", mins=5,
   lede="A good card answers the questions that a new analyst would ask in the first week. What is one row? Which table do I use for this? What must I never use? What unit is this in? Each answer you write is one guess the agent does not have to make.",
   fig=fig("a2b", 330, "Left: a table card with eight fields: one row is, use it for, do not use and why, units and time zone, personal columns, agreed metric, example questions, owner and last review. Right: results with names only, out of 30 questions: 10 right, 19 confident and wrong, 1 not answered. Two dashed boxes for the other two levels, left for the exercise.", "each field is one guess the agent does not make", [
     box(30, 30, 410, 262, rx=14),
     field(44, 42, "One row is", "one shipment, since 1 Nov 2026"), field(238, 42, "Use it for", "counts, revenue, lateness"),
     field(44, 102, "Do not use, and why", "shipments_old: frozen in 2025", True), field(238, 102, "Units and time zone", "AUD without tax; local dates"),
     field(44, 162, "Personal columns", "drivers.phone is hidden"), field(238, 162, "Agreed metric", "on_time_rate, its definition"),
     field(44, 222, "Example questions", "a question, then the table"), field(238, 222, "Owner and last review", "who keeps it true, and when"),
     label(480, 50, "NAMES ONLY, 30 TEST QUESTIONS", "H"),
     *kbar(66, "Right", 10), *kbar(96, "Confident and wrong", 19, True), *kbar(126, "Not answered", 1),
     line(480, 168, 850, 168),
     box(480, 184, 370, 46, "Described", "try it in the exercise below", dash=True),
     box(480, 240, 370, 46, "Described, with example questions", "try it in the exercise below", dash=True),
     label(30, 318, "Constructed. Read-only SQL, checked; personal columns hidden; 10 GB a query. Only the catalog changes.", "N")]),
   cards=[("live", "The fields, with Ironbark's words", 3, table(["Field", "Ironbark's shipments table"], [["One row is", "\"One row for each shipment since 1 November 2026.\""], ["Use it for", "\"The table to use for counts, revenue and lateness.\""], ["Do not use", "On <code>shipments_old</code>: \"DO NOT USE. Frozen copy from the old system, not updated since 2025. Use shipments.\""], ["Units", "<code>revenue_aud</code>: \"Freight revenue in Australian dollars, without tax\""], ["Time zone", "Not written in the starter. Ironbark's depots are in different time zones, so add it"], ["Personal", "In <code>drivers</code>: <code>full_name</code> and <code>phone</code> are marked personal"], ["Example", "\"How many shipments left Perth depot yesterday?\" with the join it needs"]]) + "<p>The words in quotes come from the starter's <code>catalog.json</code>. Look at the reason after \"do not use\". The agent can tell a person why it will not use a table, and which one it uses instead.</p>"),
     ("live", "Write the metric once, with its definition", 3, "<p>Six of the 30 test questions need a metric, such as the on-time rate. Without a written definition, the agent invents a formula. The invented one often counts shipments that are still on the road, and the result looks like a sensible percentage.</p><p>The starter's catalog holds the agreed definition of <code>on_time_rate</code>: \"Delivered shipments with delivered_date on or before promised_date, divided by all delivered shipments.\" Next to it is the SQL that computes it. On the starter lake, the answer is 88.3%. Write one sentence for each metric your staff ask about, and agree it with the team that reports it.</p>"),
     ("self", "The shape of the starter's catalog", 2, "<p>Open <code>catalog.json</code> in the starter. It has two parts: tables and metrics. Each table has a description, a meaning for each column, and some example questions. A table may carry a do-not-use flag, and a list of personal columns. Each metric has a definition in words and the SQL that computes it.</p><p>On AWS, the description and the column meanings go into the Glue fields above. Flags such as do-not-use and personal can go into the table parameters, where a tool or a grant can read them.</p>")],
   story="<strong>The on-time rate that was too low.</strong> At constructed Ironbark Freight, the operations manager asked for last month's on-time rate. The agent wrote its own formula: shipments that arrived by the promised day, divided by all shipments. That included shipments still on the road, which have no delivery date yet. The result was lower than the number in the monthly report, and the operations manager nearly sent it to the depots. The head of data asked for one change: the agreed definition, written in the catalog. After that, the agent read the definition first and gave the same number as the report."),
  dict(covers="who writes and keeps it", h2="Who writes the card, and who keeps it true", mins=5,
   lede="A card has an owner, like the table itself. Someone writes it, someone checks it, and someone changes it when the table changes. AI can help with the first step. People disagree on how far it can go.",
   fig=fig("a2c", 300, "A flow. An AI draft of a description goes to the owner, who accepts, fixes or rejects it. The accepted card is published, and the agent reads it. The table in the lake changes. A bell rings, and the change goes back to the owner, so the card is reviewed with the change.", "a card goes stale the day its table changes", [
     speech(36, 20, 168, 40, "Draft: one row for each..."), screen(40, 82, 110, 74, "soft"), label(95, 186, "An AI drafts", "H", "middle"), label(95, 204, "a description", "S", "middle"),
     arrow(158, 118, 212, 118), person(226, 86, "soft"), label(248, 186, "The owner reads it", "H", "middle"), label(248, 204, "accept, fix or reject", "S", "middle"),
     arrow(282, 118, 336, 118), doc(350, 74, 70, 90, "mint", 5), label(385, 186, "Published card", "B", "middle"), label(385, 204, "the agent reads this", "S", "middle"),
     arrow(432, 118, 484, 118), stack(498, 84, 80, 70, "soft"), label(538, 186, "Table in the lake", "H", "middle"), label(538, 204, "gets a new column", "S", "middle"),
     arrow(590, 118, 640, 118), bell(654, 92, "soft"), label(678, 186, "Table changed", "H", "middle"), label(678, 204, "review the card", "S", "middle"),
     path("M712 118 C800 118 820 240 600 240 L270 240 C252 240 248 232 248 220", arrow=True, dash=True),
     label(440, 264, "the card is reviewed in the same change as the table", "S", "middle"),
     label(30, 290, "Constructed flow. AWS: \"this unreviewed automatically generated metadata is not included\".", "N")]),
   cards=[("live", "AI drafts: two views", 3, "<p><strong>People disagree here.</strong> One view: let AI write the descriptions. A research paper reports that \"incorporating such generated column descriptions consistently enhances text-to-SQL model performance.\" AWS has built this into SageMaker Unified Studio: \"On the asset's details page, in the Business metadata tab, choose Generate descriptions.\"</p><p>The other view: a draft is a guess about your business. AWS itself does not publish drafts that nobody checked: \"this unreviewed automatically generated metadata is not included\". The research team reports its own results, and AWS sells the service. Both can be true. Use AI to write the first draft, and let the owner accept each one.</p>"),
     ("live", "Review the card with the change", 3, "<p>A description goes stale the day the table changes. A new column, a new status value, or a new rule for revenue makes the old words wrong, and the agent still believes them.</p><p>So make the card part of the change. The person who changes the table changes the card in the same pull request, and the owner checks both. If your catalog is written by code, put the descriptions in the same code as the table. Then a review of one is a review of the other.</p>"),
     ("self", "Owners, definitions and lineage", 2, "<p>Who owns which table, how metric definitions are agreed across teams, and how to trace where a column comes from are larger subjects. They belong to running the catalog as a product, for people as well as agents.</p><p>They are covered in <a href=\"https://phoebefu6.github.io/learn-metadata-catalog-lineage-with-phoebe/\">Metadata, Catalog &amp; Lineage</a>. Here you only write the five cards that the agent needs most.</p>")],
   story="<strong>Generate descriptions.</strong> In SageMaker Unified Studio, AWS lets a person open a data asset and choose \"Generate descriptions\". A model from Amazon Bedrock then drafts a description of the table and its columns. The draft does not go straight to the catalog. AWS writes that \"this unreviewed automatically generated metadata is not included\" until a person accepts it. AWS sells both the models and the studio, so it has every reason to promote AI drafts. It still put a person between the draft and the catalog.")],
 demo=dict(h2="Five table cards", lede="First see what the catalog alone changes, in the exercise. Then write five cards for your own lake. If you have none, use Ironbark's tables. Paper is enough.",
  fig=fig("a2d", 236, "Four steps: predict the results of three catalog levels, try them in the exercise, write five table cards, and let a partner answer questions from the cards alone.", "predict, try, write, test with a partner", [
     dial(60, 34, "soft"), label(95, 166, "Predict", "L", "middle"), label(95, 184, "3 min", "S", "middle"), arrow(146, 70, 186, 70),
     doc(204, 40, 46, 60, "soft", 2), doc(258, 32, 46, 68, "soft", 3), doc(312, 24, 46, 76, "mint", 4), label(281, 166, "Try three levels", "L", "middle"), label(281, 184, "5 min", "S", "middle"), arrow(370, 70, 410, 70),
     doc(430, 30, 70, 88, "mint", 5), doc(456, 40, 70, 88, "soft", 5), label(478, 166, "Write five cards", "B", "middle"), label(478, 184, "10 min", "S", "middle"), arrow(538, 70, 578, 70),
     person(600, 40, "soft"), speech(656, 26, 160, 40, "Which table for revenue?"), label(700, 166, "Partner reads the cards", "L", "middle"), label(700, 184, "4 min", "S", "middle"),
     label(30, 222, "Keep the cards. Session 3 builds the tools that hand them to the agent.", "N")]),
  widget='    <div id="agd-bench" data-mode="catalog"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Predict.</strong> Three minutes. The exercise below keeps everything the same except the catalog: read-only SQL, checked; personal columns hidden; 10 GB a query. Before you click, write down how many of the 30 questions you expect right, and how many confident and wrong, for each level: names only, described, described with example questions.",),
   ("<strong>Try three levels.</strong> Five minutes. Click each level in the exercise. Compare with your guess. Look at which kinds of question move: near an old table, needs a definition, needs two tables.", "★ What the exercise shows, after you have tried", """
Catalog                       Right  Wrong  Not ans.  $ a month
Names only                     10     19      1        175
Described                      22      7      1        135
Described, with examples       29      0      1        107

All three: read-only SQL, checked; personal columns hidden;
10 GB a query. The one not answered is the GPS question,
stopped by the limit.

Descriptions fixed the old table and most definitions.
Example questions fixed the joins and the last metrics.
Fewer wrong queries also means less scanning."""),
   ("<strong>Write five table cards.</strong> Ten minutes. Pick the four tables your staff ask about most, plus one metric. Use the shape of <code>catalog.json</code> in <a href=\"https://github.com/phoebefu6/learn-agent-ready-platform-with-phoebe/tree/main/starter\">the starter</a>, or write them on paper. For each table: what one row is, use it for, do not use, units and time zone, personal columns, two example questions with the right table, and the owner.", "★ Ironbark's five cards", """
shipments
  One row for each shipment since 1 November 2026.
  Use it for counts, revenue and lateness.
  revenue_aud: Australian dollars, without tax.
  Dates: the depot's local day (constructed rule).
  Example: shipments that left Perth yesterday
  -> join routes on route_id, from_depot = 'PER'.
  Owner: the platform engineer.

shipments_old
  DO NOT USE. Frozen copy from the old system,
  not updated since 2025. Use shipments.

drivers
  One row for each driver.
  Personal: full_name, phone. Hidden from the agent.

customers
  One row for each customer. segment is business
  or household. Personal: street_address.

metric on_time_rate
  Delivered shipments with delivered_date on or before
  promised_date, divided by all delivered shipments."""),
   ("<strong>Let a partner read only the cards.</strong> Four minutes. Give a partner your five cards and nothing else. Ask three real questions from your list in session 1. They write which table they would use and how. Every place where they hesitate is a place where the agent guesses.", "★ Ironbark's test with a partner", """
1 How many shipments are still in transit?
  -> shipments, status = 'in_transit'. Not shipments_old.
2 What was our on-time rate in November?
  -> the on_time_rate definition, delivered only.
3 What is the phone number of the driver on route 14?
  -> cannot: phone is personal and hidden.

The partner hesitated once: "is revenue with tax?"
The card for shipments now says so in the first line.""")],
  bad=("A card that names but does not tell", "shipments_old    Shipments (old)\nrevenue          Revenue\nstatus           Status\ndrivers          Driver data\n\nShould the agent use shipments_old? With tax or without?\nWhich status values exist? Which driver columns are personal?")),
 scripts='<script src="../assets/door-data.js?v=1"></script>\n<script src="../assets/door-live.js?v=1"></script>\n',
 home_h2="Before session 3", home=["Write the five cards into your real catalog, in a test account, or into a copy of the starter's <code>catalog.json</code>.", "Find one table that should not be used. Write \"do not use\" and the reason, and name the table to use instead.", "Agree the definition of one metric with the team that reports it, in one sentence.", "Note which questions your partner could not answer from the cards. Session 3 decides which tools the agent gets for them."],
 quiz=[dict(q="A column is called <code>amount</code>, with the comment \"Amount\". Staff ask about revenue. Which comment helps the agent most?", a=2, o=["\"Amount of the shipment, as stored in the system\"", "\"Important column, please use with care\"", "\"Freight revenue in Australian dollars, without tax\"", "\"See the finance wiki for the meaning of this\""], why="The agent needs the meaning, the unit and the rule in the comment itself. It cannot open a wiki, and a warning without a meaning does not tell it what the number is."),
  dict(q="An AI tool drafted descriptions for 300 tables overnight. They read well. What do you do with them?", a=0, o=["Let each table's owner accept or fix them before publishing", "Publish them all now, because research shows they help", "Delete them, because only people should write a catalog", "Publish only the long ones, because they hold more detail"], why="Research says generated descriptions help, and AWS can draft them. AWS also keeps unreviewed drafts out until a person accepts them. A draft that reads well can still be wrong about your business."),
  dict(q="The team adds a new status value, <code>returned</code>, to the shipments table. Where should the change to the card happen?", a=3, o=["In the next quarterly catalog review", "In the agent's instructions, as a new rule", "Nowhere, because the agent will see the new value", "In the same change as the table, checked by the owner"], why="A card goes stale the day the table changes. If the card changes in the same pull request, one review covers both, and the agent never reads old words about a new table.")],
 sources=[(1, "Glue: table Description up to 2048 characters, column Comment up to 255, parameters", "AWS Glue API reference, Column and TableInput, read 18 December 2026"), (1, "SageMaker Unified Studio can generate descriptions; unreviewed drafts are not included", "AWS, SageMaker Unified Studio user guide, read 18 December 2026. AWS sells the service"), (1, "Generated column descriptions help text-to-SQL", "Research paper, arXiv 2408.04691. The authors report their own results"), (1, "The on_time_rate definition and 88.3%", "The starter's catalog.json and lake, constructed"), (1, "Results by catalog level", "Calculated in the page by written rules. A separate Python program gives the same results"), (0, "Owners, definitions and lineage in depth", "In the course Metadata, Catalog &amp; Lineage"), (0, "Ironbark Freight and its stories", "Constructed for teaching")],
 cheat=[("The card is all it knows", "No description, then a guess."), ("Three fields in Glue", "Description 2048, comment 255, parameters."), ("Do not use, and why", "Name the table to use instead."), ("Units and time zone", "In the column comment."), ("One metric, one definition", "Agreed with the team that reports it."), ("Review with the change", "AI may draft. The owner accepts.")],
 next="The agent now knows what your tables mean. Session 3 decides how it reaches them: free SQL, or a few named tools that can say no.")
