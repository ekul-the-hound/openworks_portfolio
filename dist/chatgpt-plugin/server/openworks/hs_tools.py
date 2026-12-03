"""MCP tools for the shared Hot Springs layer and the 20 Hot Springs workflows."""
from datetime import date

from mcp.types import ToolAnnotations  # noqa: F401

from .platform import calendar as cal, compliance, connections, live, pilot
from .hotsprings import (restaurant, str_host, lodging, bar, medical, dental, chiro, spa, salon, realestate, hvac,
                         contractor, lawn, auto, retail, marina, seniorcare, law, cpa, fitness, trainer)

READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)


def register(mcp, approvals, conn):
    def tool(fn):
        return mcp.tool(annotations=READ)(fn)

    # ---------------- shared ----------------
    @tool
    def hs_demand_calendar(start: str, days: int = 90, events_csv: str | None = None) -> dict:
        """Hot Springs daily demand index (1.0 = ordinary day) with drivers: Oaklawn race days & stakes,
        lake season, Jan-Feb lull, holidays, plus an optional local events CSV (date,name,multiplier)."""
        c = cal.demand_calendar(date.fromisoformat(start), days, events_csv)
        return {"calendar": c, "peaks": cal.peaks(c)}

    @tool
    def connections_status() -> dict:
        """Which accounting / POS / e-commerce systems are configured and in what order the AI should try them
        (official connector -> kit adapter -> CSV). Also lists setup details for QuickBooks, Square and Shopify."""
        return {"status": connections.status(), "adapters": connections.ADAPTERS}

    @tool
    def check_eligibility(country: str = "US", independent: bool = True, software_saas: bool = False,
                          vc_backed: bool = False, pe_owned: bool = False) -> dict:
        """Screen a business against OpenWorks pilot eligibility (independent U.S. small business; not SaaS/VC/PE)."""
        return compliance.openworks_eligible(dict(country=country, independent=independent, software_saas=software_saas,
                                                  vc_backed=vc_backed, pe_owned=pe_owned))

    @tool
    def compliance_lint(text: str, kind: str) -> dict:
        """Lint text before publishing. kind: fair_housing | alcohol | phi | gem_claims."""
        return {"fair_housing": compliance.fair_housing_lint, "alcohol": compliance.alcohol_ad_lint,
                "phi": compliance.phi_guard, "gem_claims": retail.listing_claims_check}[kind](text)

    # ---------------- 17 restaurant ----------------
    @tool
    def hs_restaurant_plan(avg_covers_by_weekday: dict[str, float], start: str, usage_per_cover: dict[str, float],
                           on_hand: dict[str, float], avg_check: float, target_labor_pct: float, wage: float,
                           days: int = 14) -> dict:
        """14-day covers forecast (owner history x Hot Springs calendar) -> prep/order draft and labor plan.
        avg_covers_by_weekday keys: '0'=Mon..'6'=Sun."""
        f = restaurant.covers_forecast({int(k): v for k, v in avg_covers_by_weekday.items()}, date.fromisoformat(start), days)
        return {"forecast": f, "order_draft": restaurant.prep_pars(f, usage_per_cover, on_hand),
                "labor_plan": restaurant.labor_plan(f, avg_check, target_labor_pct, wage)}

    @tool
    def hs_restaurant_prime_cost(sales: float, cogs: float, labor: float) -> dict:
        """Prime cost, food cost and labor % for the week."""
        return restaurant.prime_cost(sales, cogs, labor)

    # ---------------- 18 STR ----------------
    @tool
    def hs_str_pricing_gaps(my_rates: dict[str, float], comp_median: dict[str, float], booked: list[str]) -> list[dict]:
        """Unbooked nights priced below comps on big Hot Springs dates (raise) or above comps on slow dates (lower)."""
        return str_host.pricing_gaps(my_rates, comp_median, set(booked))

    @tool
    def hs_str_owner_statement(payouts: list[dict], deposits: list[dict], mgmt_fee_pct: float, cleaning: float) -> dict:
        """Owner statement that ties PMS payouts to bank/QuickBooks deposits."""
        return str_host.owner_statement(payouts, deposits, mgmt_fee_pct, cleaning)

    @tool
    def hs_str_compliance(max_occupancy: int, license_expires: str, today: str, listing_text: str = "") -> dict:
        """Hot Springs STR license fee estimate, renewal warning and Fair Housing lint of listing copy."""
        return {"license_fee_estimate": str_host.license_fee(max_occupancy),
                "renewal": str_host.compliance_due(license_expires, today),
                "listing_lint": str_host.listing_lint(listing_text) if listing_text else None}

    # ---------------- 19 lodging ----------------
    @tool
    def hs_lodging_pace(on_books: dict[str, int], last_year: dict[str, int], rooms: int) -> list[dict]:
        """Booking pace vs last year with demand-calendar rate/min-stay recommendations."""
        return lodging.pace(on_books, last_year, rooms)

    @tool
    def hs_lodging_housekeeping(departures: int, stayovers: int) -> dict:
        """Housekeepers needed for a day."""
        return lodging.housekeeping(departures, stayovers)

    # ---------------- 20 bar ----------------
    @tool
    def hs_bar_pour_variance(items: list[dict]) -> list[dict]:
        """Expected vs actual pour by SKU. items: {sku, sold_units, oz_per_unit, start_oz, received_oz, end_oz}."""
        return bar.pour_variance(items)

    @tool
    def hs_bar_event_order(base_units_per_day: dict[str, float], event_date: str, on_hand: dict[str, float],
                           case: dict[str, int]) -> dict:
        """Keg/case order for an event day scaled by the demand index."""
        idx, why = cal.day_index(date.fromisoformat(event_date))
        return {"index": idx, "drivers": why, "order": bar.event_order(base_units_per_day, idx, on_hand, case)}

    # ---------------- 21 medical ----------------
    @tool
    def hs_medical_access(days: list[dict], ar_rows: list[dict]) -> dict:
        """PHI-free practice dashboard: fill & no-show by weekday, overbooking suggestion, A/R by payer bucket.
        Rejects any field that isn't an allowed aggregate."""
        chk = medical.check(days + ar_rows)
        if not chk["ok"]:
            return {"refused": True, "reason": "Only de-identified aggregates allowed", **chk}
        fn = medical.fill_and_noshow(days)
        return {"by_weekday": fn, "ar_by_payer": medical.ar_by_payer(ar_rows),
                "overbook": {w: medical.overbook_suggestion(v["no_show_pct"], 20) for w, v in fn.items()}}

    # ---------------- 22 dental ----------------
    @tool
    def hs_dental_production(goal_month: float, days_worked: int, days_total: int, produced: float,
                             scheduled_remaining: float, due_count: int, scheduled_count: int,
                             deposits_by_payer: dict[str, float]) -> dict:
        """Production vs goal, recall reappointment gap, payer mix (aggregates only)."""
        return {"production": dental.production_tracker(goal_month, days_worked, days_total, produced, scheduled_remaining),
                "recall": dental.recall_gap(0, due_count, scheduled_count), "payer_mix": dental.payer_mix(deposits_by_payer)}

    # ---------------- 23 chiro ----------------
    @tool
    def hs_chiro_adherence(plans: list[dict], hour_fill: dict[str, float]) -> dict:
        """Care-plan completion, dropout point and schedule-template suggestions (de-identified)."""
        return {"plans": chiro.plan_completion(plans), "template": chiro.template_change({int(k): v for k, v in hour_fill.items()})}

    # ---------------- 24 spa ----------------
    @tool
    def hs_spa_yield(dates: list[str], base_price: dict[str, float], revenue: float = 0, rooms: int = 0,
                     open_hours: float = 0) -> dict:
        """Demand-calendar treatment pricing (capped +/-15%), locals-package days, revenue per treatment-room hour."""
        return {"plan": spa.yield_plan(dates, base_price), "revpath": spa.revpath(revenue, rooms, open_hours)}

    @tool
    def hs_spa_gift_cards(sold: list[dict], redeemed: list[dict]) -> dict:
        """Outstanding gift-card liability."""
        return spa.gift_card_liability(sold, redeemed)

    # ---------------- 25 salon ----------------
    @tool
    def hs_salon_rebook(visits_by_client: dict[str, list[str]], today: str, contacts: list[dict], hour: int,
                        capacity_hours: dict[str, float], booked_hours: dict[str, float]) -> dict:
        """Rebook interval, overdue clients (only those with SMS consent get offers), empty chair hours by stylist."""
        iv = salon.rebook_interval(visits_by_client)
        od = salon.overdue_clients(visits_by_client, today, iv) if iv else []
        return {"median_rebook_days": iv, "overdue": od, "text_offer_ok": salon.fill_offer_list(od, contacts, hour),
                "empty_chair_hours": salon.empty_chair_hours(capacity_hours, booked_hours)}

    # ---------------- 26 real estate ----------------
    @tool
    def hs_realestate_deadlines(contract_date: str, terms: dict[str, int], today: str) -> list[dict]:
        """Transaction deadline tracker. terms: {item: days after contract}."""
        return realestate.deadlines(contract_date, terms, today)

    @tool
    def hs_realestate_listing_check(text: str, my_dom: dict[str, int] | None = None,
                                    market_dom: list[int] | None = None) -> dict:
        """Fair Housing lint for listing copy + days-on-market vs area median."""
        out = {"fair_housing": realestate.listing_check(text)}
        if my_dom and market_dom:
            out["dom"] = realestate.dom_vs_market(my_dom, market_dom)
        return out

    # ---------------- 27 hvac ----------------
    @tool
    def hs_hvac_capacity(base_calls_per_day: float, highs: list[float], lows: list[float], techs: int,
                         customers: list[dict] | None = None) -> dict:
        """Weather-driven call forecast, capacity alert (with ad-spend advice) and maintenance-agreement targets."""
        f = hvac.call_forecast(base_calls_per_day, highs, lows)
        return {"forecast": f, "capacity": hvac.capacity_alert(f, techs),
                "agreement_targets": hvac.renewal_targets(customers or [])}

    # ---------------- 28 contractor ----------------
    @tool
    def hs_contractor_job_control(estimate: dict[str, float], actual: dict[str, float],
                                  last_work_dates: dict[str, str] | None = None, notice_days: int = 75,
                                  today: str | None = None) -> dict:
        """Job-cost variance + lien-notice deadline tracker (set notice_days per your attorney)."""
        out = {"variance": contractor.job_variance(estimate, actual)}
        if last_work_dates and today:
            out["lien_deadlines"] = contractor.lien_tracker(last_work_dates, notice_days, today)
        return out

    @tool
    def hs_contractor_change_order(job: str, description: str, materials: float, hours: float, rate: float) -> dict:
        """Draft a change order (customer signs before work starts)."""
        return contractor.change_order(job, description, materials, hours, rate)

    # ---------------- 29 lawn ----------------
    @tool
    def hs_lawn_routes(stops: list[dict], routes: int, records: list[dict] | None = None) -> dict:
        """Cluster recurring stops into routes and check pesticide application records for missing fields."""
        return {"routes": lawn.cluster_routes(stops, routes), "record_issues": lawn.application_record_check(records or [])}

    # ---------------- 30 auto ----------------
    @tool
    def hs_auto_shop_metrics(orders: list[dict], labor_sales: float, hours_clocked: float) -> dict:
        """Effective labor rate, comeback % by tech, parts margin."""
        return {"effective_labor_rate": auto.effective_labor_rate(labor_sales, hours_clocked), **auto.ro_metrics(orders)}

    # ---------------- 31 retail ----------------
    @tool
    def hs_retail_plan(avg_sales_by_hour: dict[str, float], day: str, units_sold: dict[str, int],
                       units_received: dict[str, int]) -> dict:
        """Event-aware staffing by hour + sell-through by SKU."""
        return {"staffing": retail.staffing({int(k): v for k, v in avg_sales_by_hour.items()}, day),
                "sell_through": retail.sell_through(units_sold, units_received)}

    @tool
    def hs_retail_consignment(sales: list[dict], consignor_share: float = 0.6) -> dict:
        """What each consignor is owed this period."""
        return retail.consignment_settlement(sales, consignor_share)

    # ---------------- 32 marina ----------------
    @tool
    def hs_marina_ops(dates: list[str], base_price: float, wind_mph: float, thunder_pct: float,
                      boats: list[dict] | None = None) -> dict:
        """Demand-calendar rental pricing, weather go/no-go and maintenance due."""
        return {"pricing": marina.pricing(dates, base_price), "weather": marina.weather_call(wind_mph, thunder_pct),
                "maintenance_due": marina.maintenance_due(boats or [])}

    # ---------------- 33 senior care ----------------
    @tool
    def hs_senior_census(occupied: int, licensed_beds: int, shifts: list[dict], sources: dict[str, dict]) -> dict:
        """Occupancy, caregiver overtime and referral funnel (no resident health details)."""
        return {"occupancy_pct": seniorcare.occupancy(occupied, licensed_beds), "overtime": seniorcare.overtime(shifts),
                "referrals": seniorcare.referral_funnel(sources)}

    # ---------------- 34 law ----------------
    @tool
    def hs_law_trust_reconcile(bank_balance: float, trust_ledger_balance: float, client_ledgers: dict[str, float]) -> dict:
        """IOLTA three-way reconciliation (attorney reviews and signs)."""
        return law.three_way(bank_balance, trust_ledger_balance, client_ledgers)

    @tool
    def hs_law_deadlines(trigger_date: str, rules: dict[str, dict], holidays: list[str] | None = None) -> dict:
        """Deadline calendar from a trigger date. rules: {name: {days, business}} - verify against court rules."""
        return law.deadline_calendar(trigger_date, rules, set(holidays or []))

    @tool
    def hs_law_conflicts(new_parties: list[str], existing_parties: list[str]) -> list[str]:
        """Exact-name conflict hits (attorney still runs the full conflict check)."""
        return law.conflict_check(new_parties, existing_parties)

    # ---------------- 35 cpa ----------------
    @tool
    def hs_cpa_close_board(clients: list[dict]) -> dict:
        """Multi-client close readiness (worst first) + drafted document requests."""
        b = cpa.board(clients)
        return {"board": b, "requests": [cpa.doc_request(c) for c in clients if cpa.readiness(c)["score"] < 80]}

    # ---------------- 36 fitness ----------------
    @tool
    def hs_fitness_churn(members: list[dict], contacts: list[dict], hour: int, classes: list[dict] | None = None) -> dict:
        """At-risk members (with whether a text is allowed) and class-fill actions."""
        return {"at_risk": fitness.at_risk(members, contacts, hour), "classes": fitness.class_fill(classes or [])}

    # ---------------- 37 gym owners & personal trainers ----------------
    @tool
    def hs_trainer_packages(packages: list[dict], today: str) -> dict:
        """Client packages: who to renew, sessions about to expire, and prepaid-session liability.
        packages: {client, trainer, sessions_bought, sessions_used, expires, price}."""
        return {"packages": trainer.package_status(packages, today), "deferred_revenue": trainer.deferred_revenue(packages)}

    @tool
    def hs_trainer_payouts(sessions: list[dict], comp: dict[str, dict], available_hours: dict[str, float]) -> dict:
        """Trainer pay (per-session or % split), gym share and utilization.
        sessions: {trainer, client, hours, price}; comp: {trainer: {type: per_session|split, rate}}."""
        return trainer.trainer_payouts(sessions, comp, available_hours)

    @tool
    def hs_trainer_clients(clients: list[dict], log: list[dict], leads: list[dict] | None = None) -> dict:
        """Client attendance check-ins, next-session load suggestions (trainer approves; pain stops progression)
        and lead -> trial -> member conversion by source."""
        return {"adherence": trainer.adherence(clients), "progression": trainer.progression(log),
                "funnel": trainer.trial_funnel(leads or [])}

    # ---------------- live connectors ----------------
    @tool
    def live_status() -> dict:
        """Which live read-only connectors (QuickBooks, Square, Shopify, Stripe) have credentials set.
        Shows variable names only, never values."""
        return live.status()

    @tool
    def live_pull(system: str, dataset: str, start: str = "", end: str = "", options: dict | None = None) -> dict:
        """Pull data straight from QuickBooks / Square / Shopify / Stripe (read-only) in the same shape the
        workflows use. system: quickbooks|square|shopify|stripe. See live_status for datasets.
        Dates YYYY-MM-DD. options: {location_id} or {location_ids} for Square."""
        try:
            rows = live.pull(system, dataset, start, end, options)
        except live.NotConfigured as e:
            return {"error": str(e), "fix": "See 00-connect-your-systems/OWNER_GUIDE.md, section 'Live connectors'."}
        except live.ReadOnlyViolation as e:
            return {"error": str(e)}
        return {"system": system, "dataset": dataset, "rows": rows, "count": len(rows) if isinstance(rows, list) else 1}

    # ---------------- measured pilot ----------------
    def _pilot_tool(fn):
        return mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, openWorldHint=False))(fn)

    @_pilot_tool
    def pilot_start(business: str, business_type: str, workflow: str, metrics: list[dict]) -> dict:
        """Start a measured pilot. metrics: [{name, unit, better: lower|higher}] (1-3 metrics from the owner guide's
        before/after table)."""
        return {"pilot_id": pilot.start(conn, business, business_type, workflow, metrics)}

    @_pilot_tool
    def pilot_measure(pilot_id: int, phase: str, values: dict[str, float], how_measured: str) -> dict:
        """Record baseline or after measurements. phase: baseline|after. Measure the same way both times."""
        pilot.measure(conn, pilot_id, phase, values, how_measured)
        return pilot.results(conn, pilot_id)

    @_pilot_tool
    def pilot_consent(pilot_id: int, consent: bool, publish_name: str = "") -> dict:
        """Record whether the owner signed the consent form to publish results (and the name to use)."""
        pilot.set_consent(conn, pilot_id, consent, publish_name)
        return {"pilot_id": pilot_id, "consent": consent}

    @tool
    def pilot_report(pilot_id: int) -> dict:
        """Before/after table and a markdown write-up for the portfolio / application."""
        return {"results": pilot.results(conn, pilot_id), "markdown": pilot.report_markdown(conn, pilot_id)}
