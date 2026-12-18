"""Run: python3 test_door.py   - builds the lake, then checks that the door holds. No MCP client needed."""
import door, make_lake
make_lake.build()
ok = 0
def refused(f, *a):
    try: f(*a)
    except door.Refused: return True
    return False
checks = [
 ("a simple count works", lambda: door.run_query("SELECT COUNT(*) FROM shipments")["rows"][0][0] == 1200),
 ("INSERT is refused", lambda: refused(door.run_query, "INSERT INTO depots VALUES ('BNE','Brisbane')")),
 ("DELETE hidden behind WITH is refused", lambda: refused(door.run_query, "WITH x AS (SELECT 1) DELETE FROM complaints")),
 ("two statements are refused", lambda: refused(door.run_query, "SELECT 1; DROP TABLE shipments")),
 ("a personal column is refused", lambda: refused(door.run_query, "SELECT phone FROM drivers")),
 ("SELECT * on a table with personal columns is refused", lambda: refused(door.run_query, "SELECT * FROM customers")),
 ("other columns of that table still work", lambda: door.run_query("SELECT COUNT(*) FROM customers WHERE segment='business'")["rows"][0][0] == 40),
 ("the do-not-use table is refused", lambda: refused(door.run_query, "SELECT COUNT(*) FROM shipments_old")),
 ("the do-not-use table is not listed", lambda: "shipments_old" not in [t["table"] for t in door.list_tables()]),
 ("describe marks hidden columns", lambda: [c["name"] for c in door.describe_table("drivers")["columns"] if c["hidden"]] == ["full_name", "phone"]),
 ("large results are cut and say so", lambda: door.run_query("SELECT shipment_id FROM shipments")["cut"] is True),
 ("an agreed metric has a value", lambda: 0 < door.explain_metric("on_time_rate")["value"] <= 100),
 ("an unknown metric is refused, not guessed", lambda: refused(door.explain_metric, "driver_happiness")),
 ("the database is unchanged", lambda: door.run_query("SELECT COUNT(*) FROM depots")["rows"][0][0] == 4),
]
for name, f in checks:
    r = bool(f()); ok += r; print(("PASS " if r else "FAIL ") + name)
print(f"{ok} of {len(checks)} passed"); raise SystemExit(0 if ok == len(checks) else 1)
