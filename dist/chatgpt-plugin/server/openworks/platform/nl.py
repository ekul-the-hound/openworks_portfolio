"""Natural-language interface. Routes plain questions to workflows.

Keyword routing works offline; swap `route` for an LLM tool-calling call
(Claude, a local Ollama model, etc.) when one is configured.
"""
ROUTES = {
    "farm": ["harvest", "market", "crop", "peach", "tomato", "plant"],
    "bookkeeper": ["profit", "expense", "tax", "receipt", "close", "categor"],
    "collections": ["invoice", "late", "owe", "collect", "dso"],
    "ads": ["ad ", "ads", "campaign", "budget", "roas", "meta", "google ads"],
    "content": ["post", "caption", "instagram", "tiktok", "review"],
    "trades": ["quote", "estimate", "job", "bid", "kitchen"],
}

def route(question: str) -> str:
    q = question.lower()
    scores = {wf: sum(k in q for k in kws) for wf, kws in ROUTES.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "unknown"

def sales_for(conn, crop: str, month: str) -> float:
    """'How much did we make on peaches this month?' -> month like '2026-07'."""
    row = conn.execute("SELECT COALESCE(SUM(sold*price),0) s FROM market_sales "
                       "WHERE lower(crop)=lower(?) AND date LIKE ?", (crop, month + "%")).fetchone()
    return round(row["s"], 2)
