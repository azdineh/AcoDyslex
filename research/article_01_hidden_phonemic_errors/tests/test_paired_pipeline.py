import json
from pathlib import Path
import unittest

from src.evaluation.paired_pipeline import evaluate

FIXTURE = Path(__file__).resolve().parents[1] / "results" / "ILLUSTRATIVE_PAIRED_INPUT.json"


class PairedPipelineTests(unittest.TestCase):
    def fixture(self):
        return json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_known_aggregate_keeps_deferrals_and_unresolved(self):
        report = evaluate(**self.fixture())
        self.assertEqual(report["paired"]["attempted"], 7)
        counts = report["word_metrics"]["counts"]
        self.assertEqual((counts["hidden"], counts["recovered"], counts["introduced_fp"]), (2, 1, 1))
        self.assertEqual(counts["reference_unresolved"], 1)
        self.assertEqual(report["word_metrics"]["rates"]["acoustic_coverage"], 5 / 7)
        self.assertEqual(report["transitions"]["error"], {"clear->flag": 1, "clear->defer": 1})
        self.assertEqual(report["transitions"]["correct"], {
            "clear->flag": 1, "flag->clear": 1, "clear->defer": 1, "clear->clear": 1})
        self.assertNotIn("fictional_", json.dumps(report))

    def test_omitted_case_cannot_raise_coverage(self):
        data = self.fixture()
        del data["acoustic"][0]
        with self.assertRaisesRegex(ValueError, "exactly once"):
            evaluate(**data)

    def test_duplicate_reference_fails(self):
        data = self.fixture()
        data["reference"][-1] = data["reference"][0]
        with self.assertRaisesRegex(ValueError, "exactly once"):
            evaluate(**data)

    def test_speaker_crossover_fails_before_scoring(self):
        data = self.fixture()
        data["manifest"][-1]["speaker"] = data["manifest"][0]["speaker"]
        with self.assertRaisesRegex(ValueError, "split audit"):
            evaluate(**data)
