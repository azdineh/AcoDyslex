"""Word-opportunity accounting; upstream adjudication and event alignment required."""
from collections import Counter
import json
import sys

LABELS = {"error", "correct", "unresolved"}
DECISIONS = {"flag", "clear", "defer"}

def score(rows):
    n = Counter()
    seen = set()
    for r in rows:
        uid = r["unit_id"]
        if uid in seen:
            raise ValueError(f"duplicate unit: {uid}")
        seen.add(uid)
        y, b, h, match = (r[k] for k in
                          ("reference", "lexical", "acoustic", "lexical_match"))
        if y not in LABELS or b not in DECISIONS or h not in DECISIONS:
            raise ValueError(f"invalid labels: {uid}")
        if match is not None and type(match) is not bool:
            raise ValueError(f"lexical_match must be boolean or null: {uid}")
        if (match is None) != (b == "defer") or (match is not None and (b == "clear") != match):
            raise ValueError(f"lexical output and deterministic baseline disagree: {uid}")
        n["attempted"] += 1
        for name, d in (("lexical", b), ("acoustic", h)):
            n[f"{name}_{y}_{d}"] += 1
            n[f"{name}_decided"] += d != "defer"
        if y == "unresolved":
            n["reference_unresolved"] += 1
            continue
        n[y] += 1
        if match and y == "error":
            n["hidden"] += 1
            n["recovered"] += h == "flag"
        if match and y == "correct":
            n["matched_correct"] += 1
            n["introduced_fp"] += h == "flag"
    def ratio(a, b):
        return a / b if b else None
    n["fn_lexical_clear"] = n["lexical_error_clear"]
    n["fn_lexical_unflagged"] = n["lexical_error_clear"] + n["lexical_error_defer"]
    n["fn_acoustic_unflagged"] = n["acoustic_error_clear"] + n["acoustic_error_defer"]
    return {"counts": dict(n), "rates": {
        "her": ratio(n["hidden"], n["error"]),
        "herr_detection": ratio(n["recovered"], n["hidden"]),
        "hidden_flag_precision": ratio(n["recovered"], n["recovered"] + n["introduced_fp"]),
        "introduced_fp_on_matched_correct": ratio(n["introduced_fp"], n["matched_correct"]),
        "lexical_missed_or_deferred": ratio(n["fn_lexical_unflagged"], n["error"]),
        "acoustic_missed_or_deferred": ratio(n["fn_acoustic_unflagged"], n["error"]),
        "lexical_fpr": ratio(n["lexical_correct_flag"], n["correct"]),
        "acoustic_fpr": ratio(n["acoustic_correct_flag"], n["correct"]),
        "lexical_coverage": ratio(n["lexical_decided"], n["attempted"]),
        "acoustic_coverage": ratio(n["acoustic_decided"], n["attempted"]),
        "reference_coverage": ratio(n["attempted"] - n["reference_unresolved"], n["attempted"]),
    }}

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(score(json.load(f)), indent=2, sort_keys=True))
