# Paired evaluation dry run — 13 December 2026

The [integrated scorer](../src/evaluation/paired_pipeline.py) checks split keys, locks both outputs and the independent reference to the same test opportunities, then produces word-level metrics and a paired decision transition table. It does not perform inference or phone alignment. It writes no identifiers in the summary. Work with any real manifest, including identity keys, requires a separately approved environment.

Reproduce from the article directory:
```sh
python -m unittest discover -s tests -p test_paired_pipeline.py -v
python -m src.evaluation.paired_pipeline results/ILLUSTRATIVE_PAIRED_INPUT.json
```

Four integration tests passed. The [fictional seven-attempt example](../results/ILLUSTRATIVE_PAIRED_OUTPUT.json) deliberately gives both methods the same 1/4 false-positive rate: one earlier false alert is removed and a different one is introduced. It also has one recovered hidden error, one deferred hidden error and one unresolved reference. The transition table makes those changes visible without implying evidence from speech or children. A missing attempt and a cross-split speaker fail instead of being silently filtered out.

No audio, model, demographic data, threshold tuning or deployment involved. Empirical evaluation remains on hold; a next independent engineering step is to test speaker-clustered uncertainty on fabricated groups and report undefined intervals without inventing events.
