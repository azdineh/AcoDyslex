"""Paired cluster bootstrap of unit-weighted rate differences."""
from random import Random


def paired_interval(clusters, *, draws=2000, seed=42, alpha=0.05):
    """Input: one (lexical events, acoustic events, eligible units) per speaker.

    Both rates use the same locked per-speaker opportunities. A null interval
    signals one contributing group or at least one undefined replicate.
    No IDs returned. This routine does not decide sampling adequacy.
    """
    rows = [tuple(row) for row in clusters]
    if type(draws) is not int or draws < 1 or not 0 < alpha < 1:
        raise ValueError("invalid interval settings")
    if any(len(row) != 3 or any(type(v) is not int for v in row)
           or not (0 <= row[0] <= row[2] and 0 <= row[1] <= row[2]) for row in rows):
        raise ValueError("invalid paired cluster counts")
    def diff(sample):
        lexical, acoustic, eligible = (sum(row[i] for row in sample) for i in range(3))
        return (acoustic - lexical) / eligible if eligible else None
    out = {"difference": diff(rows), "interval": None, "clusters": len(rows),
           "eligible_clusters": sum(row[2] > 0 for row in rows),
           "draws": draws, "undefined_draws": None, "seed": seed, "alpha": alpha}
    if out["eligible_clusters"] < 2:
        out["status"] = "too_few_eligible_clusters"
        return out
    rng = Random(seed)
    values = [diff(rng.choices(rows, k=len(rows))) for _ in range(draws)]
    out["undefined_draws"] = values.count(None)
    if out["undefined_draws"]:
        out["status"] = "undefined_replicates"
        return out
    values.sort()
    def quantile(p):
        pos = p * (len(values) - 1)
        i = int(pos)
        f = pos - i
        return (1 - f) * values[i] + f * values[min(i + 1, len(values) - 1)]
    out.update(status="computed", interval=[quantile(alpha/2), quantile(1-alpha/2)])
    return out
