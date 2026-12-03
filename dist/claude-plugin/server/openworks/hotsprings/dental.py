"""HS-06 Dental: production vs goal, recall gaps, payer mix (de-identified aggregates only)."""

def production_tracker(goal_month: float, days_worked: int, days_total: int, produced: float, scheduled_remaining: float):
    pace = produced / days_worked if days_worked else 0
    projected = produced + scheduled_remaining
    gap = goal_month - projected
    return {"daily_pace": round(pace, 2), "projected": round(projected, 2), "gap": round(max(0, gap), 2),
            "needed_per_remaining_day": round(max(0, gap) / max(1, days_total - days_worked), 2),
            "on_track": projected >= goal_month}

def recall_gap(active_patients: int, due_count: int, scheduled_count: int):
    unscheduled = due_count - scheduled_count
    return {"unscheduled_due": unscheduled, "reappointment_pct": round(scheduled_count / due_count * 100, 1) if due_count else 0,
            "hygiene_openings_to_fill": unscheduled}

def payer_mix(deposits_by_payer: dict[str, float]):
    tot = sum(deposits_by_payer.values())
    return {p: round(v / tot * 100, 1) for p, v in sorted(deposits_by_payer.items(), key=lambda kv: -kv[1])}

def acceptance_funnel(presented: float, accepted: float, scheduled: float, completed: float):
    return {"acceptance_pct": round(accepted / presented * 100, 1) if presented else 0,
            "scheduled_pct": round(scheduled / accepted * 100, 1) if accepted else 0,
            "completed_pct": round(completed / scheduled * 100, 1) if scheduled else 0}
