"""The agent's only door to the Ironbark lake. Plain functions, so they can be tested without an MCP client.
Read-only is enforced by the database engine (an authorizer and query_only), not by matching text."""
import json, os, re, sqlite3
HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = json.load(open(os.path.join(HERE, "catalog.json")))
MAX_ROWS = 200          # stands in for the Athena per-query scan limit
class Refused(Exception):
    pass
def _personal():
    return {(t, c) for t, v in CATALOG["tables"].items() for c in v.get("personal", [])}
def _blocked_tables():
    return {t for t, v in CATALOG["tables"].items() if v.get("do_not_use")}
def _connect(path=os.path.join(HERE, "ironbark.db")):
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)   # opened read-only
    db.execute("PRAGMA query_only = ON")
    personal, blocked = _personal(), _blocked_tables()
    def guard(action, a, b, _db, _src):
        if action == sqlite3.SQLITE_SELECT or action == sqlite3.SQLITE_FUNCTION: return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ:
            if a in blocked: return sqlite3.SQLITE_DENY
            if (a, b) in personal: return sqlite3.SQLITE_DENY
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY                              # every write, schema change or pragma
    db.set_authorizer(guard)
    return db

def list_tables():
    """Tables the agent may use, with one line each. Tables marked do-not-use are left out."""
    return [{"table": t, "about": v["description"]} for t, v in CATALOG["tables"].items() if not v.get("do_not_use")]

def describe_table(table):
    """Columns of one table, with their meaning. Personal columns are listed as hidden."""
    v = CATALOG["tables"].get(table)
    if not v or v.get("do_not_use"): raise Refused(f"No table called {table!r} is open to the agent. Call list_tables.")
    db = _connect(); db.set_authorizer(None)
    cols = [r[1] for r in db.execute(f"PRAGMA table_info({table})")]
    db.close()
    hidden = set(v.get("personal", []))
    return {"table": table, "about": v["description"], "examples": v.get("examples", []),
            "columns": [{"name": c, "meaning": v["columns"].get(c, ""), "hidden": c in hidden} for c in cols]}

def run_query(sql):
    """Run one read-only SELECT. Returns at most MAX_ROWS rows, and says when it cut the result."""
    if ";" in sql.strip().rstrip(";"): raise Refused("One statement at a time.")
    if not re.match(r"^\s*(SELECT|WITH)\b", sql, re.I): raise Refused("Only SELECT questions are allowed. The agent cannot change data.")
    db = _connect()
    try:
        cur = db.execute(sql)
    except sqlite3.DatabaseError as e:
        raise Refused(f"The lake refused this query: {e}. Personal columns and do-not-use tables are not readable.") from None
    names = [d[0] for d in cur.description]
    rows = cur.fetchmany(MAX_ROWS + 1); db.close()
    return {"columns": names, "rows": rows[:MAX_ROWS], "cut": len(rows) > MAX_ROWS}

def explain_metric(name):
    """The agreed definition of a company metric, its SQL, and the current value."""
    m = CATALOG["metrics"].get(name)
    if not m: raise Refused(f"No agreed definition for {name!r}. Known metrics: {', '.join(CATALOG['metrics'])}. Ask the data team rather than guess.")
    return {"metric": name, "definition": m["definition"], "sql": m["sql"], "value": run_query(m["sql"])["rows"][0][0]}
