"""Workflow 3 - Collections and cash-flow assistant."""
import math
from datetime import date, timedelta
from ..platform import approvals

def risk_score(avg_days_late: float, late_ratio: float, invoice_amount: float, days_outstanding: int):
    """Logistic score 0-1: probability this invoice is paid late."""
    z = -2.0 + 0.06 * avg_days_late + 2.5 * late_ratio + 0.0002 * invoice_amount + 0.03 * days_outstanding
    return round(1 / (1 + math.exp(-z)), 3)

SEQUENCE = [  # (days past due, channel, tone)
    (0, "email", "friendly"),
    (7, "email", "firm"),
    (14, "text", "firm"),
    (30, "phone", "direct"),
]

def next_step(days_past_due: int, risk: float):
    """High-risk customers move through the sequence about twice as fast."""
    speed = 2.0 if risk > 0.6 else 1.0
    step = None
    for d, ch, tone in SEQUENCE:
        if days_past_due * speed >= d:
            step = (ch, tone)
    return step

def pay_link(invoice_id: int, amount: float, provider="stripe"):
    # Placeholder: generate via Stripe Payment Links / Square Checkout API in production.
    return f"https://pay.example.com/{provider}/inv-{invoice_id}?amt={amount:.2f}"

def draft_reminder(conn, invoice: dict, customer: str, days_past_due: int, risk: float,
                   sms_consent: bool = False):
    step = next_step(days_past_due, risk)
    if not step:
        return None
    ch, tone = step
    if ch == "text" and not sms_consent:   # never text without recorded consent
        ch = "email"
    body = {"friendly": "Just a reminder", "firm": "Your invoice is now overdue",
            "direct": "Call script: confirm receipt, ask for a pay date, offer a plan"}[tone]
    msg = (f"{body}, {customer}: invoice #{invoice['id']} for ${invoice['amount']:.2f}. "
           f"Pay here: {pay_link(invoice['id'], invoice['amount'])} (reply PLAN for a payment plan)")
    # Never sent directly - queued for owner approval
    return approvals.submit(conn, "collections", "send_message", {"channel": ch, "text": msg})

def apply_payment(conn, invoice_id: int, paid_on: str):
    """Auto-reconcile: close the invoice, which stops its reminder sequence."""
    conn.execute("UPDATE invoices SET status='paid', paid_on=? WHERE id=?", (paid_on, invoice_id))
    conn.commit()
    approvals.log(conn, "collections", "invoice_paid", str(invoice_id))

def dso(invoices: list[dict]):
    """Days sales outstanding per customer (paid invoices)."""
    by = {}
    for i in invoices:
        if i.get("paid_on"):
            d = (date.fromisoformat(i["paid_on"]) - date.fromisoformat(i["issued"])).days
            by.setdefault(i["customer"], []).append(d)
    return {c: round(sum(v) / len(v), 1) for c, v in by.items()}

def deposit_recommendations(invoices, late_threshold=3):
    late = {}
    for i in invoices:
        if i.get("paid_on") and i["paid_on"] > i["due"]:
            late[i["customer"]] = late.get(i["customer"], 0) + 1
    return [c for c, n in late.items() if n >= late_threshold]

def expected_collections(open_invoices, risk_of):
    """Feeds workflow 2's cash-flow forecast: (expected_date, amount)."""
    out = []
    for i in open_invoices:
        r = risk_of(i)
        delay = int(30 * r)
        out.append((date.fromisoformat(i["due"]) + timedelta(days=delay), i["amount"] * (1 - 0.1 * r)))
    return out
