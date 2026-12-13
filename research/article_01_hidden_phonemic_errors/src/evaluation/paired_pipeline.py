"""Evaluate two already produced, paired word-level outputs; no inference."""
import json
import sys
from collections import Counter

from .metrics import score
from .split_audit import check_split, require_paired_units


def evaluate(manifest, reference, lexical, acoustic, *, disjoint_prompts=False):
    """All three streams must cover exactly the test attempts in the manifest."""
    rows = list(manifest)
    audit = check_split(rows, disjoint_prompts=disjoint_prompts)
    if not audit["ok"]:
        raise ValueError("manifest split audit failed")
    expected = [row["unit_id"] for row in rows if row["role"] == "test"]
    streams = {"reference": list(reference), "lexical": list(lexical), "acoustic": list(acoustic)}
    paired = require_paired_units(expected, {
        name: [row["unit_id"] for row in group] for name, group in streams.items()
    })
    if not paired["ok"]:
        raise ValueError("reference and outputs must each cover the locked test exactly once")
    gold, lex, ac = ({row["unit_id"]: row for row in streams[name]}
                    for name in ("reference", "lexical", "acoustic"))
    data = [dict(unit_id=u, reference=gold[u]["label"], lexical=lex[u]["decision"],
                 acoustic=ac[u]["decision"], lexical_match=lex[u]["match"])
            for u in expected]
    metrics = score(data)
    transitions = {label: Counter() for label in ("error", "correct", "unresolved")}
    for row in data:
        transitions[row["reference"]][row["lexical"] + "->" + row["acoustic"]] += 1
    return {"split": audit, "paired": paired, "word_metrics": metrics,
            "transitions": {k: dict(v) for k, v in transitions.items()}}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(evaluate(**json.load(f)), sort_keys=True, indent=2))
