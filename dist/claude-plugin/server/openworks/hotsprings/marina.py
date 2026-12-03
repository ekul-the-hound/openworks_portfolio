"""HS-16 Marina / boat rental / fishing guide: fleet yield, weather ops, maintenance, deposit check."""
from datetime import date
from ..platform.calendar import day_index

def revenue_per_boat_day(revenue: float, boats: int, days: int):
    return round(revenue / (boats * days), 2) if boats and days else 0

def weather_call(wind_mph: float, thunder_pct: float, max_wind=20, max_thunder=40):
    if wind_mph > max_wind or thunder_pct > max_thunder:
        return {"decision": "cancel/reschedule", "offer": "free reschedule or full refund", "notify": "approval required"}
    if wind_mph > max_wind * 0.75 or thunder_pct > max_thunder * 0.6:
        return {"decision": "watch", "offer": "morning-only option", "notify": "draft heads-up"}
    return {"decision": "go"}

def pricing(dates: list[str], base: float, max_up=0.25):
    return [{"date": d, "price": round(base * min(1 + max_up, max(0.85, day_index(date.fromisoformat(d))[0] ** 0.5)), 0),
             "drivers": day_index(date.fromisoformat(d))[1]} for d in dates]

def maintenance_due(boats: list[dict], interval_hours=100):
    return [b["boat"] for b in boats if b["engine_hours"] - b["last_service_hours"] >= interval_hours]

def deposit_check(bookings: list[dict], refunds: list[dict]):
    refunded = {r["booking"] for r in refunds}
    return [b for b in bookings if b["status"] == "cancelled_weather" and b["booking"] not in refunded]
