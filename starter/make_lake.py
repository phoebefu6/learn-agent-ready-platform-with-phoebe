"""Build ironbark.db: a small local copy of the constructed Ironbark Freight lake (SQLite stands in for Athena).
Run: python3 make_lake.py   (no network, no AWS account)"""
import os, random, sqlite3
HERE = os.path.dirname(os.path.abspath(__file__))
def build(path=os.path.join(HERE, "ironbark.db")):
    if os.path.exists(path): os.remove(path)
    rnd = random.Random(7)
    db = sqlite3.connect(path)
    db.executescript("""
    CREATE TABLE depots(depot_id TEXT PRIMARY KEY, city TEXT);
    CREATE TABLE routes(route_id INTEGER PRIMARY KEY, from_depot TEXT, to_city TEXT, km INTEGER, runs_sunday INTEGER);
    CREATE TABLE drivers(driver_id INTEGER PRIMARY KEY, full_name TEXT, phone TEXT, home_depot TEXT, started TEXT);
    CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, name TEXT, segment TEXT, street_address TEXT, city TEXT);
    CREATE TABLE shipments(shipment_id INTEGER PRIMARY KEY, customer_id INTEGER, route_id INTEGER, driver_id INTEGER,
        ship_date TEXT, promised_date TEXT, delivered_date TEXT, status TEXT, pallets INTEGER, revenue_aud REAL);
    CREATE TABLE shipments_old(shipment_id INTEGER, customer_id INTEGER, ship_date TEXT, status TEXT);
    CREATE TABLE complaints(complaint_id INTEGER PRIMARY KEY, shipment_id INTEGER, opened TEXT, closed TEXT);
    """)
    depots = [("PER", "Perth"), ("SYD", "Sydney"), ("ADL", "Adelaide"), ("DRW", "Darwin")]
    db.executemany("INSERT INTO depots VALUES (?,?)", depots)
    routes = [(i + 1, depots[i % 4][0], c, km, int(i % 3 == 0)) for i, (c, km) in enumerate(
        [("Fremantle", 25), ("Newcastle", 160), ("Mount Barker", 35), ("Katherine", 320), ("Bunbury", 175), ("Wollongong", 85),
         ("Murray Bridge", 75), ("Palmerston", 22), ("Geraldton", 420), ("Gosford", 77), ("Victor Harbor", 82), ("Alice Springs", 1500),
         ("Mandurah", 72), ("Orange", 255)])]
    db.executemany("INSERT INTO routes VALUES (?,?,?,?,?)", routes)
    first = ["Ana", "Ben", "Chen", "Dee", "Eli", "Femi", "Gus", "Hana", "Ivo", "Jaz", "Kai", "Lin"]
    db.executemany("INSERT INTO drivers VALUES (?,?,?,?,?)", [(i + 1, f"{n} Example", f"04{rnd.randint(10000000, 99999999)}", depots[i % 4][0], f"2026-{1 + i % 12:02d}-0{1 + i % 9}") for i, n in enumerate(first)])
    db.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", [(i + 1, f"Customer {i + 1}", "business" if i % 3 else "household", f"{rnd.randint(1, 200)} Sample Street", ["Fremantle", "Perth", "Sydney", "Adelaide"][i % 4]) for i in range(60)])
    rows, sid = [], 40000
    for day in range(1, 31):
        for _ in range(40):
            sid += 1; r = rnd.choice(routes); late = rnd.random() < .12
            ship = f"2026-11-{day:02d}"; prom = f"2026-11-{min(day + 2, 30):02d}"
            dl = f"2026-11-{min(day + (3 if late else 2), 30):02d}" if day < 28 else None
            rows.append((sid, rnd.randint(1, 60), r[0], rnd.randint(1, 12), ship, prom, dl, "delivered" if dl else "in_transit", rnd.randint(1, 6), round(rnd.uniform(80, 900), 2)))
    db.executemany("INSERT INTO shipments VALUES (?,?,?,?,?,?,?,?,?,?)", rows)
    db.executemany("INSERT INTO shipments_old VALUES (?,?,?,?)", [(r[0], r[1], r[4], "in_transit") for r in rows[:300]])
    db.executemany("INSERT INTO complaints VALUES (?,?,?,?)", [(i + 1, rows[i * 37][0], rows[i * 37][4], None if i % 4 == 0 else rows[i * 37][5]) for i in range(30)])
    db.commit(); db.close(); return path
if __name__ == "__main__":
    print("wrote", build())
