"""Small stdlib statistics helpers shared across workflows."""
import math
from statistics import mean, pstdev

def linear_fit(xs, ys):
    """Least-squares slope and intercept."""
    mx, my = mean(xs), mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0:
        return 0.0, my
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    return slope, my - slope * mx

def interval(values, z=1.28):
    """Mean with an ~80% range."""
    m = mean(values)
    s = pstdev(values) if len(values) > 1 else m * 0.2
    return max(0.0, m - z * s), m, m + z * s

def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))
