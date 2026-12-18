#!/usr/bin/env python3
"""Write index.html for learn-agent-ready-platform-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🧭", G, "Follow one staff question through seven hops, and mark the four doors that decide what happens.", ["Seven hops", "Four doors", "Confident and wrong"], None),
 "a2": ("📇", G, "Write the catalog for the agent: what each table is for, which to avoid, and example questions.", ["Descriptions", "Do not use", "Examples"], None),
 "a3": ("🔌", Y, "Give the agent a few narrow tools instead of the whole database, and let it say no.", ["Few tools", "Inputs and limits", "Refusals"], None),
 "a4": ("🚪", Y, "Read-only by the grant, personal columns hidden in the lake, and a price on every question.", ["Read-only", "Hidden columns", "Limits"], "the main exercise"),
 "a5": ("🎯", O, "Test 30 questions with known answers, and decide how often wrong is too often.", ["Known answers", "The bar", "Cost of a right answer"], None),
 "a6": ("🚀", O, "Put the whole Ironbark platform on one page, and decide who signs and who is on call.", ["The whole path", "The review", "On call"], "final demo"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "The path", "a2": "The catalog", "a3": "Tools", "a4": "One door", "a5": "The test", "a6": "Launch"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "Agent-Ready\nPlatform", "centerColor": "#0B3F3B", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 I am new to data agents", [(f"S{i}", L[f"a{i}"]) for i in range(1, 7)], "in order, one or two a week"),
        path("🔒 I must make one safe now", [("S1", L["a1"]), ("S4", L["a4"]), ("S5", L["a5"])], "locks first, then the test"),
        path("🎯 It answers, but wrongly", [("S2", L["a2"]), ("S3", L["a3"]), ("S5", L["a5"])], "the catalog, the tools, the test"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six hands-on sessions: let an AI agent answer staff questions from an AWS data lake, with the right answers, no personal data, no writes and a capped bill. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Agent-Ready Data Platform with Phoebe">
<meta property="og:description" content="Let an AI agent use your data lake safely: catalog, tools, read-only grants, limits and a test. Six hands-on sessions.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-agent-ready-platform-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-agent-ready-platform-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Agent-Ready Data Platform with Phoebe">
<meta name="twitter:description" content="Let an AI agent use your data lake safely: catalog, tools, read-only grants, limits and a test. Six hands-on sessions.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-agent-ready-platform-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Agent-Ready Data Platform with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · AI &amp; LLMs</div>
    <h1>Agent-Ready <span class="accent">Data Platform</span></h1>
    <p class="sub">For data and platform engineers and their leads. Staff want to ask the data lake a question in plain words. An AI agent can answer, and it can also show personal data, change a table or give a wrong number that sounds sure. Learn to build the doors around it on AWS, and to test it before anybody relies on it. No AWS account needed.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="36">36</b><span>designs of one agent</span></div>
      <div class="stat"><b data-count="10">10</b><span>of them pass the launch bar</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🧾</h2>
      <p class="plede">Each session ends with one page for your own platform. The worked example is a freight company whose staff want to ask its data lake questions in plain words.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>safe and tested</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Bring an agent you run or plan, and ten questions your staff really ask. If you have none, use Ironbark's.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The company is made up, and the AWS and MCP rules are real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Ironbark Freight, its lake, its 30 questions and the results</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>The starter MCP server and its local lake</td><td>Yours to keep and change. It runs on a laptop with SQLite in place of Athena. <a href="https://github.com/phoebefu6/learn-agent-ready-platform-with-phoebe/tree/main/starter">Read the starter</a></td></tr>
      <tr><td>Results of the exercises</td><td>Calculated in your browser by written rules, and matched by a separate program. They show how the doors work, not how your agent will score</td></tr>
      <tr><td>AWS rules, the MCP specification and quotes</td><td>Read at the original source on 18 December 2026. They change, so check them again before you build</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All six sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-agent-ready-platform-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-agent-launch-with-phoebe/">Agent Launch Gate ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
