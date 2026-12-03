"""Workflow 5 - AI content studio."""
import re
from collections import Counter
from statistics import mean
from ..platform import approvals

LIMITS = {"instagram": 2200, "facebook": 63206, "x": 280, "tiktok": 2200, "google_business": 1500}
SIZES = {"instagram": (1080, 1350), "facebook": (1200, 630), "tiktok": (1080, 1920),
         "x": (1600, 900), "google_business": (1200, 900)}

def voice_profile(past_posts: list[str]):
    words = [w for p in past_posts for w in re.findall(r"[a-z']+", p.lower())]
    return {
        "avg_len": round(mean(len(p) for p in past_posts)),
        "emoji_rate": round(mean(bool(re.search(r"[\U0001F300-\U0001FAFF]", p)) for p in past_posts), 2),
        "exclaim_rate": round(mean(p.count("!") for p in past_posts), 2),
        "top_words": [w for w, _ in Counter(w for w in words if len(w) > 3).most_common(10)],
    }

def plan_ideas(inventory: dict[str, dict], events: list[str], weather: str):
    ideas = []
    over = [p for p, v in inventory.items() if v["on_hand"] > 1.5 * v["weekly_sales"]]
    ideas += [f"Promote {p} (overstocked)" for p in over]
    ideas += [f"Tie-in post: {e}" for e in events]
    if "rain" in weather.lower():
        ideas.append("Rainy day: cozy/comfort post (soup, indoor items)")
    return ideas

def fit_caption(text: str, platform: str):
    lim = LIMITS[platform]
    return text if len(text) <= lim else text[: lim - 1].rsplit(" ", 1)[0] + "…"

def reel_script(product: str, hook: str):
    return {"hook (0-3s)": hook, "shots": [f"Close-up of {product}", "Hands at work",
            "Customer reaction / result", "Logo + call to action"], "cta": "Visit us this Saturday"}

def resize_plan(platforms):
    return {p: SIZES[p] for p in platforms}

def best_times(posts: list[dict]):
    """posts: {'type','hour','engagement'} -> best type and hour."""
    by_type, by_hour = {}, {}
    for p in posts:
        by_type.setdefault(p["type"], []).append(p["engagement"])
        by_hour.setdefault(p["hour"], []).append(p["engagement"])
    return (max(by_type, key=lambda k: mean(by_type[k])), max(by_hour, key=lambda k: mean(by_hour[k])))

def queue_post(conn, platform, caption, when):
    return approvals.submit(conn, "content", "publish_post",
                            {"platform": platform, "caption": fit_caption(caption, platform), "when": when})

def review_reply(review: dict):
    """review {'stars','name','text'} -> (draft, escalate?)"""
    # Complaints are never answered automatically - the owner writes or approves the reply
    if review["stars"] <= 2:
        return (f"Hi {review['name']}, we're sorry to hear this. Please reach out so we can make it right.", True)
    return (f"Thanks so much, {review['name']}! We appreciate you.", False)


def gbp_post(offer: str, cta: str = "Call now", url: str = ""):
    """Google Business Profile 'update' post (1,500 char limit), queued for approval like any post."""
    text = fit_caption(f"{offer}\n\n{cta}" + (f": {url}" if url else ""), "google_business")
    return {"platform": "google_business", "text": text, "button": cta}
