import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.bookkeeper import engine as e

def test_categorization_accuracy_on_labeled_set():
    c = e.Categorizer()
    right = sum(c.categorize(t["description"], t["vendor"])[0] == t["category"] for t in D["labeled"])
    assert right / len(D["labeled"]) >= 0.9

def test_unknown_vendor_goes_to_review():
    c = e.Categorizer()
    cat, conf, _ = c.categorize("MISC 99812", "Unknown LLC")
    assert c.needs_review(conf)

def test_duplicate_and_new_subscription_flagged():
    flags = {f for f, _ in e.anomalies(D["transactions"])}
    assert "duplicate" in flags and "new subscription" in flags

def test_summary_explains_driver():
    s = e.monthly_summary(D["this_month"], D["last_month"])
    assert "feed rose $410" in s.lower()

def test_tax_is_labeled_for_cpa():
    assert "not tax advice" in e.cpa_worksheet(40000, 3)["label"].lower()
