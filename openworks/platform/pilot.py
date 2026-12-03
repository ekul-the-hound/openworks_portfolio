"""Measured pilot: baseline -> run the workflow -> measure again -> a shareable before/after report.

A pilot is one business + one workflow + 1-3 metrics, measured the same way twice (baseline week and
after 2-4 weeks of use). Results stay in the local OpenWorks database until the owner signs the
consent form and approves what gets published.
"""
import json
from datetime import date

SCHEMA = """
CREATE TABLE IF NOT EXISTS pilots (id INTEGER PRIMARY KEY, business TEXT, business_type TEXT, workflow TEXT,
    started TEXT, metrics TEXT, consent_to_publish INTEGER DEFAULT 0, publish_name TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS pilot_measurements (id INTEGER PRIMARY KEY, pilot_id INTEGER, phase TEXT,
    measured_on TEXT, metric TEXT, value REAL, how_measured TEXT);
"""


def _init(conn):
    conn.executescript(SCHEMA)


def start(conn, business: str, business_type: str, workflow: str, metrics: list[dict], started: str | None = None):
    """metrics: [{name, unit, better: 'lower'|'higher'}]"""
    _init(conn)
    for m in metrics:
        if m.get("better") not in ("lower", "higher"):
            raise ValueError(f"metric {m.get('name')}: 'better' must be 'lower' or 'higher'")
    cur = conn.execute("INSERT INTO pilots (business, business_type, workflow, started, metrics) VALUES (?,?,?,?,?)",
                       (business, business_type, workflow, started or date.today().isoformat(), json.dumps(metrics)))
    conn.commit()
    return cur.lastrowid


def measure(conn, pilot_id: int, phase: str, values: dict[str, float], how_measured: str = "", measured_on: str | None = None):
    """phase: 'baseline' or 'after'. Use the same method both times (write it in how_measured)."""
    _init(conn)
    if phase not in ("baseline", "after"):
        raise ValueError("phase must be 'baseline' or 'after'")
    names = {m["name"] for m in json.loads(conn.execute("SELECT metrics FROM pilots WHERE id=?", (pilot_id,)).fetchone()[0])}
    unknown = set(values) - names
    if unknown:
        raise ValueError(f"unknown metrics {sorted(unknown)}; this pilot tracks {sorted(names)}")
    for k, v in values.items():
        conn.execute("INSERT INTO pilot_measurements (pilot_id, phase, measured_on, metric, value, how_measured) "
                     "VALUES (?,?,?,?,?,?)", (pilot_id, phase, measured_on or date.today().isoformat(), k, float(v), how_measured))
    conn.commit()


def set_consent(conn, pilot_id: int, consent: bool, publish_name: str = ""):
    _init(conn)
    conn.execute("UPDATE pilots SET consent_to_publish=?, publish_name=? WHERE id=?", (int(consent), publish_name, pilot_id))
    conn.commit()


def results(conn, pilot_id: int):
    _init(conn)
    p = conn.execute("SELECT * FROM pilots WHERE id=?", (pilot_id,)).fetchone()
    metrics = json.loads(p["metrics"])
    rows = []
    for m in metrics:
        get = lambda ph: conn.execute("SELECT value, measured_on, how_measured FROM pilot_measurements WHERE pilot_id=? "
                                      "AND metric=? AND phase=? ORDER BY id DESC LIMIT 1", (pilot_id, m["name"], ph)).fetchone()
        b, a = get("baseline"), get("after")
        r = {"metric": m["name"], "unit": m.get("unit", ""), "better": m["better"],
             "baseline": b["value"] if b else None, "after": a["value"] if a else None,
             "how_measured": (a or b)["how_measured"] if (a or b) else ""}
        if b and a:
            change = a["value"] - b["value"]
            r["change"] = round(change, 2)
            r["change_pct"] = round(change / b["value"] * 100, 1) if b["value"] else None
            r["improved"] = change < 0 if m["better"] == "lower" else change > 0
        rows.append(r)
    return {"pilot": dict(p), "rows": rows, "complete": all(r.get("after") is not None and r.get("baseline") is not None for r in rows)}


def report_markdown(conn, pilot_id: int):
    """Before/after write-up. Uses the business name only if the owner consented; otherwise a description."""
    r = results(conn, pilot_id)
    p = r["pilot"]
    who = p["publish_name"] if p["consent_to_publish"] and p["publish_name"] else f"A {p['business_type']} in Hot Springs, AR"
    lines = [f"# Pilot result: {p['workflow']}", "", f"**Business:** {who}  ", f"**Started:** {p['started']}", "",
             "| Measure | Before | After | Change |", "|---|---|---|---|"]
    for x in r["rows"]:
        if x.get("change") is None:
            lines.append(f"| {x['metric']} | {x['baseline'] if x['baseline'] is not None else '-'} | "
                         f"{x['after'] if x['after'] is not None else '-'} | not measured yet |")
            continue
        arrow = "better" if x["improved"] else "worse"
        pct = f" ({x['change_pct']:+}%)" if x["change_pct"] is not None else ""
        lines.append(f"| {x['metric']} ({x['unit']}) | {x['baseline']:g} | {x['after']:g} | {x['change']:+g}{pct}, {arrow} |")
    methods = {x["how_measured"] for x in r["rows"] if x["how_measured"]}
    if methods:
        lines += ["", "**How it was measured:** " + "; ".join(sorted(methods))]
    lines += ["", "_Self-reported by the business; measured the same way before and after. Small sample, one business._"]
    if not p["consent_to_publish"]:
        lines += ["", "> Not cleared for publishing yet - get the signed consent form first."]
    return "\n".join(lines)
