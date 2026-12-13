# Speaker-clustered uncertainty: synthetic check

Resample whole speakers with replacement and use the same draw for both methods. Compute acoustic minus lexical rate on the pooled eligible units per draw; a speaker with more eligible words contributes more to this estimand. For a speaker-average effect, specify a separate estimand. Inputs are one validated count triplet per independent speaker; the function does not check grouping provenance or choose any threshold.

Five synthetic tests passed: identical outcomes yield zero paired contrast; unequal speaker sizes use the intended unit-weighted rate; missing/single-cluster support yields no interval; zero-denominator resamples are counted rather than quietly discarded; malformed counts are rejected. The conservative suppression rule is a technical placeholder, not a validated small-sample inference procedure. Before a real study, prespecify design, adequate independent speaker counts per endpoint, handling of rare errors and how cohort or site dependence changes inference.

Run from the article directory: `python -m unittest discover -s tests -p test_cluster_intervals.py -v`. No cohort, recording, model, or measured performance. No Kaggle launch or submission. The next empirical milestone still requires an authorized independently annotated corpus.
