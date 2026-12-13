"""Reference CTC forward score, not a model runner or a diagnostic tool."""
from math import exp, isfinite, log, log1p

NEG_INF = float("-inf")

def _add(a, b):
    if a == NEG_INF:
        return b
    if b == NEG_INF:
        return a
    h, l = max(a, b), min(a, b)
    return h + log1p(exp(l - h))

def ctc_log_probability(frame_log_probs, tokens, blank):
    """Sum all CTC paths whose collapse equals tokens; reject missing scores."""
    labels = tuple(tokens)
    if blank in labels:
        raise ValueError("the target token sequence must not include CTC blank")
    frames = tuple(frame_log_probs)
    if not frames:
        return 0.0 if not labels else NEG_INF
    extended = [blank]
    for token in labels:
        extended.extend((token, blank))
    for frame in frames:
        if any(k not in frame for k in extended):
            raise ValueError("missing token or blank in frame")
        if any((not isfinite(frame[k]) and frame[k] != NEG_INF) or frame[k] > 0
               for k in extended):
            raise ValueError("expected log probabilities, not arbitrary logits")
    prev = [NEG_INF] * len(extended)
    prev[0] = frames[0][blank]
    if labels:
        prev[1] = frames[0][labels[0]]
    for row in frames[1:]:
        cur = [NEG_INF] * len(extended)
        for j, token in enumerate(extended):
            v = prev[j]
            if j:
                v = _add(v, prev[j - 1])
            if j >= 2 and token != blank and token != extended[j - 2]:
                v = _add(v, prev[j - 2])
            cur[j] = v + row[token]
        prev = cur
    return _add(prev[-2], prev[-1]) if labels else prev[0]

def contrast(frame_log_probs, accepted, alternatives, blank):
    """Compute score only. It does not set a decision threshold or probability."""
    frames = tuple(frame_log_probs)
    a, b = list(accepted), list(alternatives)
    if not frames or not a or not b:
        return None
    a, b = [tuple(s) for s in a], [tuple(s) for s in b]
    if set(a) & set(b):
        raise ValueError("accepted and competing sequence sets must be disjoint")
    def best(ss):
        return max(ctc_log_probability(frames, s, blank) / max(1, len(s)) for s in ss)
    qa, qb = best(a), best(b)
    if not isfinite(qa) or not isfinite(qb):
        return None
    return qb - qa
