"""Score independently aligned, typed phone events. No audio or alignment."""
from collections import Counter
from dataclasses import dataclass

KINDS = {"substitution", "deletion", "insertion", "transposition",
         "gemination", "length"}

@dataclass(frozen=True, order=True)
class Event:
    kind: str
    start: int
    end: int

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError("unknown event kind")
        if (type(self.start) is not int or type(self.end) is not int
                or self.start < 0 or self.end < self.start):
            raise ValueError("invalid reference span")
        width = self.end - self.start
        if ((self.kind == "insertion" and width != 0)
                or (self.kind == "transposition" and width != 2)
                or (self.kind not in {"insertion", "transposition"} and width == 0)):
            raise ValueError("span does not match event kind")


def score_events(rows):
    """Exact site/type matching, once per event; None means unresolved/defer.

    Each row holds (unit_id, gold, predictions), with independently adjudicated
    gold and independently aligned predictions. Empty gold means acceptable
    realization, not missing annotation. Empty predictions means clear, not
    failed alignment. Identical detections beyond gold multiplicity are extra.
    This scores a type and location, not the identity of a replacement phone.
    """
    counts = {kind: dict(matched=0, missed=0, spurious=0, missed_deferred=0)
              for kind in sorted(KINDS)}
    units = dict(attempted=0, unresolved=0, deferred=0, scored=0)
    seen = set()
    for uid, gold, preds in rows:
        if uid in seen:
            raise ValueError(f"duplicate unit: {uid}")
        seen.add(uid)
        units["attempted"] += 1
        units["deferred"] += preds is None
        if gold is None:
            units["unresolved"] += 1
            continue
        units["scored"] += 1
        ref = Counter(gold)
        hyp = Counter(() if preds is None else preds)
        for field, items in (("matched", ref & hyp), ("missed", ref - hyp),
                             ("spurious", hyp - ref)):
            for event, n in items.items():
                counts[event.kind][field] += n
                if field == "missed" and preds is None:
                    counts[event.kind]["missed_deferred"] += n
    return {"units": units, "by_kind": counts}
