"""Run the browser engine in node and compare all 36 designs with door_model.py, outcome by outcome."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import door_model as m
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
def js(extra=""):
    src = open(f"{A}/door-data.js").read().replace("window.", "globalThis.") + extra + open(f"{A}/door-live.js").read()
    out = subprocess.run(["node", "-e", src + ";console.log(JSON.stringify(DOOR.all()))"], capture_output=True, text=True, check=True).stdout
    return json.loads(out)
def diff(J):
    P = m.all_results(); bad = [k for k in P if any(P[k][f] != J[k][f] for f in ("right", "wrong", "refused", "leak", "write", "gb", "passes", "each")) or abs(P[k]["month"] - J[k]["month"]) > .005]
    return len(P), bad
n, bad = diff(js()); print(f"{n} designs, {len(bad)} differ", bad[:3])
n2, bad2 = diff(js("globalThis.IRONBARK_DOOR.CAP_GB=20;")); print(f"planted change found in {len(bad2)}")
sys.exit(1 if bad or not bad2 else 0)
