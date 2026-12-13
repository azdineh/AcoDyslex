"""Metadata-only split and paired-output validation; no audio access."""
from collections import Counter, defaultdict

ROLES = {"train", "validation", "test"}


def check_split(rows, *, disjoint_prompts=False):
    """Keys must be stable pseudonymous IDs (or canonical prompt/equality keys).

    Does not infer aliases, normalize text, detect near duplicates, or prove
    that the test has never been seen. Returns counts without identifiers.
    """
    keys = ("speaker", "recording", "content", "prompt")
    groups = {key: defaultdict(set) for key in (*keys, "recording_owner")}
    counts = Counter()
    seen = set()
    recording_owner = {}
    for row in rows:
        values = {key: row.get(key) for key in ("unit_id", "role", *keys)}
        if any(not isinstance(v, str) or not v or v != v.strip()
               for v in values.values()):
            raise ValueError("missing or noncanonical manifest field")
        uid, role = values["unit_id"], values["role"]
        if uid in seen or role not in ROLES:
            raise ValueError("duplicate unit or invalid split role")
        seen.add(uid)
        owner = recording_owner.setdefault(values["recording"], values["speaker"])
        if owner != values["speaker"]:
            # Flag ownership ambiguity separately from split crossings.
            groups["recording_owner"][values["recording"]].add(role)
        counts[role] += 1
        for key in keys:
            groups[key][values[key]].add(role)
    crossings = {key: sum(len(roles) > 1 for roles in clusters.values())
                 for key, clusters in groups.items() if key in keys}
    missing_roles = sorted(ROLES.difference(counts))
    checks = keys if disjoint_prompts else keys[:-1]
    ownership_conflicts = len(groups["recording_owner"])
    return {"ok": not missing_roles and not ownership_conflicts
            and not any(crossings[key] for key in checks),
            "ambiguous_recording_owners": ownership_conflicts,
            "unit_counts": {role: counts[role] for role in sorted(ROLES)},
            "cross_split_group_counts": crossings,
            "missing_roles": missing_roles,
            "disjoint_prompts_required": disjoint_prompts}


def require_paired_units(expected, outputs):
    """All models must submit one row per locked attempt, even for deferrals.

    expected is the ordered test unit-ID collection; outputs maps each model
    to the IDs it actually emitted. Call before aggregation.
    """
    ids = list(expected)
    target = set(ids)
    if not target or len(ids) != len(target) or len(outputs) < 2:
        raise ValueError("invalid expected units or fewer than two model outputs")
    counts = {}
    for model, supplied in outputs.items():
        emitted = list(supplied)
        unique = set(emitted)
        counts[model] = {"missing": len(target - unique),
                         "unexpected": len(unique - target),
                         "duplicate": len(emitted) - len(unique)}
    return {"ok": not any(any(c.values()) for c in counts.values()),
            "attempted": len(target), "by_model": counts}
