"""Approval center: every AI suggestion that moves money or messages a customer waits here."""
import json
from datetime import datetime

# Actions that are never executed without a human "yes"
GATED_KINDS = {"send_message", "move_money", "change_budget", "publish_post", "send_quote"}

def _now():
    return datetime.now().isoformat(timespec="seconds")

def log(conn, actor, action, detail=""):
    conn.execute("INSERT INTO audit_log (ts, actor, action, detail) VALUES (?,?,?,?)",
                 (_now(), actor, action, detail))
    conn.commit()

def submit(conn, workflow: str, kind: str, payload: dict) -> int:
    cur = conn.execute("INSERT INTO approvals (created, workflow, kind, payload) VALUES (?,?,?,?)",
                       (_now(), workflow, kind, json.dumps(payload)))
    conn.commit()
    log(conn, workflow, "submitted", f"{kind} #{cur.lastrowid}")
    return cur.lastrowid

def pending(conn):
    return conn.execute("SELECT * FROM approvals WHERE status='pending' ORDER BY id").fetchall()

def decide(conn, approval_id: int, approve: bool, reason: str = "", actor: str = "owner"):
    status = "approved" if approve else "rejected"
    conn.execute("UPDATE approvals SET status=?, decided=?, reason=? WHERE id=?",
                 (status, _now(), reason, approval_id))
    conn.commit()
    log(conn, actor, status, f"#{approval_id} {reason}")

def is_approved(conn, approval_id: int) -> bool:
    row = conn.execute("SELECT status FROM approvals WHERE id=?", (approval_id,)).fetchone()
    return bool(row) and row["status"] == "approved"
