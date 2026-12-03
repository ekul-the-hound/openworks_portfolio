"""Workflow 4 - Marketing performance and budget optimizer."""
import math
import random
from ..platform.stats import norm_cdf

def last_click(conversions: list[dict]):
    out = {}
    for c in conversions:
        out[c["last_channel"]] = out.get(c["last_channel"], 0) + c["revenue"]
    return out

def media_mix(spend: dict[str, list[float]], sales: list[float], ridge=1.0):
    """Simple ridge regression of weekly sales on log-spend per channel (stdlib)."""
    chans = list(spend)
    X = [[math.log1p(spend[c][t]) for c in chans] for t in range(len(sales))]
    n = len(chans)
    # normal equations: (X'X + rI) b = X'y
    A = [[sum(r[i] * r[j] for r in X) + (ridge if i == j else 0) for j in range(n)] for i in range(n)]
    b = [sum(r[i] * y for r, y in zip(X, sales)) for i in range(n)]
    for i in range(n):                       # Gaussian elimination
        p = A[i][i] or 1e-9
        for j in range(i + 1, n):
            f = A[j][i] / p
            A[j] = [a - f * c for a, c in zip(A[j], A[i])]
            b[j] -= f * b[i]
    coef = [0.0] * n
    for i in reversed(range(n)):
        coef[i] = (b[i] - sum(A[i][j] * coef[j] for j in range(i + 1, n))) / (A[i][i] or 1e-9)
    return dict(zip(chans, (round(c, 2) for c in coef)))

def response(spend, a, k):
    """Diminishing returns: revenue = a * (1 - e^(-spend/k))."""
    return a * (1 - math.exp(-spend / k))

def marginal_roas(spend, a, k):
    return a / k * math.exp(-spend / k)

def thompson_allocate(campaigns: dict[str, dict], budget: float, draws=2000, seed=0):
    """Bayesian bandit: Beta(conversions, misses) per campaign; share = P(best)."""
    rng = random.Random(seed)
    wins = {c: 0 for c in campaigns}
    for _ in range(draws):
        samp = {c: rng.betavariate(1 + v["conv"], 1 + v["clicks"] - v["conv"]) * v["value"]
                for c, v in campaigns.items()}
        wins[max(samp, key=samp.get)] += 1
    floor = 0.1 / len(campaigns)      # keep funding tests
    share = {c: floor + (1 - 0.1) * w / draws for c, w in wins.items()}
    return {c: round(budget * s, 2) for c, s in share.items()}

def cap_changes(current: dict, proposed: dict, max_pct=0.2):
    out = {}
    for c, new in proposed.items():
        old = current.get(c, new)
        out[c] = round(min(max(new, old * (1 - max_pct)), old * (1 + max_pct)), 2)
    return out

def sample_size(p_base, lift, alpha=0.05, power=0.8):
    z_a, z_b = 1.96, 0.84
    p2 = p_base * (1 + lift)
    pbar = (p_base + p2) / 2
    n = ((z_a * math.sqrt(2 * pbar * (1 - pbar)) + z_b * math.sqrt(p_base * (1 - p_base) + p2 * (1 - p2))) ** 2
         / (p2 - p_base) ** 2)
    return math.ceil(n)

def ab_test(conv_a, n_a, conv_b, n_b, alpha=0.05):
    pa, pb = conv_a / n_a, conv_b / n_b
    p = (conv_a + conv_b) / (n_a + n_b)
    se = math.sqrt(p * (1 - p) * (1 / n_a + 1 / n_b))
    z = (pb - pa) / se if se else 0
    pval = 2 * (1 - norm_cdf(abs(z)))
    winner = ("B" if pb > pa else "A") if pval < alpha else None
    return {"p_value": round(pval, 4), "winner": winner}

def creative_scores(ads: list[dict]):
    """Average CTR by tag (theme/format/hook) to suggest what to test next."""
    agg = {}
    for ad in ads:
        for tag in ad["tags"]:
            s = agg.setdefault(tag, [0, 0])
            s[0] += ad["clicks"]; s[1] += ad["impressions"]
    return dict(sorted(((t, round(c / i, 4)) for t, (c, i) in agg.items()), key=lambda kv: -kv[1]))


MIN_CLICKS, MIN_CONVERSIONS = 300, 20

def enough_data(clicks: int, conversions: int):
    """Small businesses often lack the volume for reliable conclusions - say so honestly."""
    return clicks >= MIN_CLICKS and conversions >= MIN_CONVERSIONS

def weekly_review(campaigns: dict[str, dict], current_spend: dict[str, float], weekly_budget: float):
    """Plain-English weekly ad review. Budget moves are proposals only (owner approves)."""
    thin = [c for c, v in campaigns.items() if not enough_data(v["clicks"], v["conv"])]
    if len(thin) == len(campaigns):
        return {"recommendation": "Not enough data yet to move budget. Keep spend steady for another week.",
                "proposed": dict(current_spend), "thin_data": thin}
    ok = {c: v for c, v in campaigns.items() if c not in thin}
    alloc = thompson_allocate(ok, weekly_budget - sum(current_spend.get(c, 0) for c in thin))
    alloc.update({c: current_spend.get(c, 0) for c in thin})
    capped = cap_changes(current_spend, alloc)
    moves = [f"{c}: ${current_spend.get(c,0):.0f} -> ${capped[c]:.0f}" for c in capped
             if abs(capped[c] - current_spend.get(c, 0)) >= 1]
    return {"recommendation": "; ".join(moves) or "No changes this week.", "proposed": capped, "thin_data": thin}
