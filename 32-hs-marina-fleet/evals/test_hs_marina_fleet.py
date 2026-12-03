import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import marina as e

def test_weather_cancel_and_maintenance():
    assert e.weather_call(D["wind_mph"], D["thunder_pct"])["decision"] == "cancel/reschedule"
    assert e.maintenance_due(D["boats"]) == ["Pontoon 1"]

def test_july_4th_weekend_priced_up_feb_down():
    p = {x["date"]: x["price"] for x in e.pricing(D["dates"], D["base_price"])}
    assert p["2027-07-03"] > 300 > p["2027-02-02"]
