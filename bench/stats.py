"""Small statistics helpers for the report: Wilson, exact McNemar, Holm, ROC AUC, cluster bootstrap."""
import math

import numpy as np

Z95 = 1.959963984540054


def wilson(k, n, z=Z95):
    """Wilson score interval for k successes in n trials -> (lo, hi); (nan, nan) when n == 0."""
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, centre - half), min(1.0, centre + half))


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from the discordant counts: 2 * P(Bin(b+c, 0.5) <= min(b, c)), capped at 1."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def holm(pvals):
    """Holm-Bonferroni adjusted p-values, in the input order."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj, running = [0.0] * m, 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvals[i]))
        adj[i] = running
    return adj


def auc(pos, neg):
    """ROC AUC = P(pos > neg) + 0.5 P(pos == neg); nan when either side is empty."""
    if len(pos) == 0 or len(neg) == 0:
        return math.nan
    p, q = np.asarray(pos, float)[:, None], np.asarray(neg, float)[None, :]
    return float(((p > q).sum() + 0.5 * (p == q).sum()) / (p.size * q.size))


def cluster_bootstrap_rate(flags, clusters, resamples=1000, seed=42):
    """95% percentile interval of the rate of `flags` (0/1), resampling whole clusters (source_id)."""
    ids = {}
    sums, counts = [], []
    for f, c in zip(flags, clusters):
        if c not in ids:
            ids[c] = len(sums)
            sums.append(0)
            counts.append(0)
        sums[ids[c]] += int(f)
        counts[ids[c]] += 1
    sums, counts = np.array(sums, float), np.array(counts, float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(sums), size=(resamples, len(sums)))
    rates = sums[idx].sum(1) / counts[idx].sum(1)
    return (float(np.percentile(rates, 2.5)), float(np.percentile(rates, 97.5)))
