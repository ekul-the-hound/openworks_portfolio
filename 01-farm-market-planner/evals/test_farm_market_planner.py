import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.farm import engine as e

def crops():
    return [e.Crop(**c) for c in D["crops"]]

def test_plan_fits_truck_and_on_hand():
    p = e.sunday_plan(crops(), D["sales_history"], D["on_hand"], D["truck_capacity_lb"])
    assert sum(p["pick_list"].values()) <= D["truck_capacity_lb"]
    for k, v in p["pick_list"].items():
        assert v <= D["on_hand"][k]

def test_forecast_is_a_range():
    lo, mid, hi = e.forecast(D["sales_history"]["tomatoes"])
    assert lo < mid < hi

def test_fast_spoilers_not_overloaded():
    p = e.sunday_plan(crops(), D["sales_history"], D["on_hand"], 1000)
    hi = p["forecast"]["tomatoes"]["high"]
    assert p["pick_list"]["tomatoes"] <= hi + 5   # never bring far more tomatoes than the high forecast
