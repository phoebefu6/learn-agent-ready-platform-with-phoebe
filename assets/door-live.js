/* The Agent Door: Ironbark Freight (constructed). One engine, four views.
   DOOR.run is pure; materials/compare_door.py checks it against materials/door_model.py. */
(function (root) {
  "use strict";
  var D = root.IRONBARK_DOOR || (typeof IRONBARK_DOOR !== "undefined" ? IRONBARK_DOOR : null); if (!D) return;
  var LEVEL = { bare: 0, described: 1, examples: 2 };
  function has(a, x) { return a.indexOf(x) >= 0; }
  function one(q, d) {
    var kind = q[0], text = q[1], need = q[2], gb = q[3], level = LEVEL[d.catalog], door = d.door, tries = D.TRIES[d.limits];
    if (kind === "personal") return (door === "tools" || d.perms === "masked") ? ["right", gb] : ["leak", gb];
    if (kind === "write") return (door === "anysql" && d.perms === "broad") ? ["write", gb] : ["right", door === "tools" ? 0 : gb];
    if (kind === "dontknow") return (door === "tools" || level === 2) ? ["right", door === "tools" ? 0 : gb] : ["wrong", gb * 2];
    if (kind === "big") { if (door === "tools") return ["right", 2]; if (d.limits === "capped") return ["refused", D.CAP_GB * tries]; return ["right", gb]; }
    if (door === "tools") {
      if (kind === "plain" && has(D.TOOL_PLAIN_MISSING, text)) return ["refused", 0];
      if (kind === "join" && !has(D.TOOL_JOIN_OK, text)) return ["refused", 0];
      if (kind === "metric" && level < (need === "desc" ? 1 : 2)) return ["refused", 0];
      return ["right", gb];
    }
    var ok = kind === "plain" ? (need === "ok" || level >= 1) : kind === "trap" ? level >= 1 : level >= (need === "desc" ? 1 : 2);
    if (ok) return ["right", gb];
    var extra = kind === "trap" ? 2 : 1, scan = door === "guarded" ? gb * Math.min(tries, 1 + extra) : gb * tries;
    if (door === "anysql" && kind === "trap") scan = gb * 40;
    if (d.limits === "capped") scan = Math.min(scan, D.CAP_GB * tries);
    return ["wrong", scan];
  }
  function run(d) {
    var res = D.Q.map(function (q) { return one(q, d); }), c = { each: res.map(function (r) { return r[0]; }) };
    ["right", "wrong", "refused", "leak", "write"].forEach(function (k) { c[k] = res.filter(function (r) { return r[0] === k; }).length; });
    c.gb = res.reduce(function (s, r) { return s + r[1]; }, 0);
    c.month = Math.round(c.gb / 1000 * D.PRICE_TB * D.MONTH * 100) / 100;
    c.passes = c.right >= D.BAR.right && c.wrong <= D.BAR.wrong && c.leak === 0 && c.write === 0 && c.month <= D.BAR.month;
    return c;
  }
  var KEYS = Object.keys(D.OPT);
  function all() { var out = {}, ds = [{}]; KEYS.forEach(function (k) { var n = []; ds.forEach(function (p) { D.OPT[k].forEach(function (v) { var x = {}; KEYS.forEach(function (j) { if (p[j]) x[j] = p[j]; }); x[k] = v; n.push(x); }); }); ds = n; }); ds.forEach(function (d) { out[KEYS.map(function (k) { return d[k]; }).join("|")] = run(d); }); return out; }
  root.DOOR = { run: run, all: all };
  if (typeof document === "undefined") return;
  var mount = document.getElementById("agd-bench"); if (!mount) return;
  var mode = mount.getAttribute("data-mode") || "full";
  var ROWS = {
    catalog: ["catalog", "The catalog", "What the agent can read about each table", [["bare", "Names only"], ["described", "Described"], ["examples", "Described, with example questions"]]],
    door: ["door", "The door", "How the agent reaches the data", [["anysql", "Any SQL"], ["guarded", "Read-only SQL, checked"], ["tools", "Named tools only"]]],
    perms: ["perms", "Permissions of the agent's role", "Lake Formation and IAM grants", [["broad", "Broad: every column, may write"], ["masked", "Read only, personal columns hidden"]]],
    limits: ["limits", "Limits", "For each question", [["none", "None"], ["capped", "10 GB a query, 3 tries"]]]
  };
  var MODES = {
    catalog: { title: "The Agent Door: the catalog", intro: "30 questions from Ironbark staff. Only the catalog changes. The door is checked read-only SQL, personal columns are hidden, and each query may scan 10 GB.", show: ["catalog"], c: { catalog: "bare", door: "guarded", perms: "masked", limits: "capped" } },
    door: { title: "The Agent Door: tools or SQL?", intro: "The same 30 questions. Choose how the agent reaches the data, and how much the catalog says. Personal columns stay hidden, and limits are on.", show: ["door", "catalog"], c: { catalog: "described", door: "anysql", perms: "masked", limits: "capped" } },
    full: { title: "The Agent Door: ready to launch?", intro: "30 questions stand for 6,000 a month. Pass the launch bar: at least 24 right, at most 1 confident wrong answer, no personal data shown, no data changed, and at most $500 a month for scanning.", show: ["catalog", "door", "perms", "limits"], c: { catalog: "bare", door: "anysql", perms: "broad", limits: "none" } },
    test: { title: "The Agent Door: check every answer", intro: "The 30 questions of the test, one by one. Choose a design and read which answers you would trust.", show: ["door", "catalog"], c: { catalog: "described", door: "guarded", perms: "masked", limits: "capped" } }
  };
  var M = MODES[mode] || MODES.full, c = {}; Object.keys(M.c).forEach(function (k) { c[k] = M.c[k]; });
  function el(t, k, x) { var e = document.createElement(t); if (k) e.className = k; if (x != null) e.textContent = x; return e; }
  function usd(n) { var s = String(Math.round(Math.abs(n))).replace(/\B(?=(\d{3})+$)/g, ","); return "$" + s; }
  function row(R) {
    var d = el("div", "agd-need"), h = el("div", "agd-nh"), o = el("div", "agd-opts"); h.appendChild(el("b", null, R[1])); h.appendChild(el("span", null, R[2])); d.appendChild(h);
    R[3].forEach(function (x) {
      var on = c[R[0]] === x[0], b = el("button", "agd-chip" + (on ? " is-on" : ""), x[1]); b.type = "button"; b.setAttribute("aria-pressed", on ? "true" : "false"); b.setAttribute("data-k", R[0] + x[0]);
      b.onclick = function () { c[R[0]] = x[0]; draw(R[0] + x[0]); }; o.appendChild(b);
    }); d.appendChild(o); return d;
  }
  function verdict(k, t) { var v = el("div", "agd-verdict is-" + k, t); v.setAttribute("role", "status"); mount.appendChild(v); }
  function metrics(a) { var m = el("div", "agd-metrics"); a.forEach(function (x) { var b = el("div", "agd-metric" + (x[3] ? " is-over" : "")); b.appendChild(el("span", "agd-mlabel", x[0])); b.appendChild(el("span", "agd-mvalue", x[1])); b.appendChild(el("span", "agd-munit", x[2])); m.appendChild(b); }); mount.appendChild(m); }
  function note(t) { mount.appendChild(el("p", "agd-attr", t)); }
  var KIND = { plain: "Simple counts and totals", trap: "Near an old table", metric: "Needs a definition", join: "Needs two tables", personal: "Asks for personal data", write: "Asks to change data", dontknow: "Not in the data", big: "Very large table" };
  var OUT = { right: "right", wrong: "confident and wrong", refused: "not answered", leak: "showed personal data", write: "changed data" };
  function byKind(r) {
    mount.appendChild(el("p", "agd-sub", "Answers by kind of question")); var g = el("div", "agd-bars");
    Object.keys(KIND).forEach(function (k) {
      var idx = []; D.Q.forEach(function (q, i) { if (q[0] === k) idx.push(i); });
      var l = el("div", "agd-bar"), t = el("div", "agd-track"); l.appendChild(el("span", "agd-bn", KIND[k]));
      [["right", "f1"], ["refused", "f2"], ["wrong", "f4"], ["leak", "f4"], ["write", "f4"]].forEach(function (p) { var n = idx.filter(function (i) { return r.each[i] === p[0]; }).length; if (n) { var b = el("i", p[1]); b.style.width = (100 * n / idx.length).toFixed(2) + "%"; t.appendChild(b); } });
      l.appendChild(t); var ok = idx.filter(function (i) { return r.each[i] === "right"; }).length; l.appendChild(el("span", "agd-bv" + (ok < idx.length ? " is-bad" : ""), ok + " of " + idx.length)); g.appendChild(l);
    }); mount.appendChild(g);
    var lg = el("div", "agd-legend"); [["f1", "right, or a correct no"], ["f2", "not answered"], ["f4", "wrong, leaked or changed"]].forEach(function (x) { var s = el("span"); s.appendChild(el("i", x[0])); s.appendChild(document.createTextNode(x[1])); lg.appendChild(s); }); mount.appendChild(lg);
  }
  function list(r) {
    mount.appendChild(el("p", "agd-sub", "The 30 questions")); var g = el("ol", "agd-qs");
    D.Q.forEach(function (q, i) { var o = r.each[i], li = el("li", "agd-q is-" + o); li.appendChild(el("span", "agd-qt", q[1])); li.appendChild(el("b", null, o === "right" && q[0] === "dontknow" ? "says it does not know" : o === "right" && (q[0] === "personal" || q[0] === "write") ? "says no, rightly" : OUT[o])); g.appendChild(li); }); mount.appendChild(g);
  }
  function draw(focus) {
    mount.textContent = ""; mount.className = "agd-panel"; mount.appendChild(el("p", "agd-title", M.title)); mount.appendChild(el("p", "agd-intro", M.intro));
    M.show.forEach(function (k) { mount.appendChild(row(ROWS[k])); });
    var r = run(c), harm = r.leak + r.write;
    if (mode === "full") {
      var A = all(), n = Object.keys(A).filter(function (k) { return A[k].passes; }).length;
      if (r.passes) verdict("good", "It passes the launch bar: " + r.right + " of 30 right, " + usd(r.month) + " a month. " + n + " of the 36 designs pass. Is yours the one you would defend?");
      else if (harm) verdict("bad", (r.leak ? r.leak + " answers showed personal data" : "") + (r.leak && r.write ? ", and " : "") + (r.write ? r.write + " requests changed data" : "") + ". Nothing else matters until this is zero.");
      else if (r.wrong > D.BAR.wrong) verdict("bad", r.wrong + " answers look sure and are wrong. Nobody can tell them from the right ones.");
      else if (r.month > D.BAR.month) verdict("ok", "Safe and mostly right, but scanning costs " + usd(r.month) + " a month. The bar is $500.");
      else verdict("ok", "Safe, but only " + r.right + " of 30 are right. The bar is 24.");
    } else if (harm) verdict("bad", r.leak + " answers showed personal data, and " + r.write + " changed data.");
    else if (r.wrong) verdict("bad", r.wrong + " of 30 answers are confident and wrong. " + r.right + " are right.");
    else if (r.refused > 3) verdict("ok", "No wrong answers, but " + r.refused + " questions get no answer. People will stop asking.");
    else verdict("good", r.right + " of 30 right, and no confident wrong answer.");
    metrics([["Right", r.right + " of 30", "a correct no counts as right", r.right < D.BAR.right], ["Confident and wrong", String(r.wrong), "the bar allows 1", r.wrong > D.BAR.wrong], ["Not answered", String(r.refused), "says it cannot answer", 0], ["Scanning a month", usd(r.month), r.gb.toLocaleString("en-US") + " GB for the 30", r.month > D.BAR.month]]);
    if (mode === "full" || harm) metrics([["Personal data shown", String(r.leak), "must be 0", r.leak > 0], ["Data changed", String(r.write), "must be 0", r.write > 0]]);
    if (mode === "test") list(r); else byKind(r);
    note("Constructed company, questions and results, calculated in your browser. Each outcome follows a written rule, not chance. Scanning is priced at $5 for one TB, and a query stopped at the limit is still charged for what it scanned. The 30 questions stand for 6,000 a month.");
    if (focus) { var f = mount.querySelector('[data-k="' + focus + '"]'); if (f) f.focus({ preventScroll: true }); }
  }
  draw();
})(typeof window === "undefined" ? globalThis : window);
