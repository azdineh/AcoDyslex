import unittest
from src.evaluation.metrics import score

def unit(i, y, b, h, m):
    return dict(unit_id=i, reference=y, lexical=b, acoustic=h, lexical_match=m)

class MetricsTests(unittest.TestCase):
    def test_hidden_is_subset_of_lexical_misses(self):
        r = score([unit("a","error","clear","flag",True),
                   unit("b","error","flag","flag",False),
                   unit("c","error","defer","defer",None)])
        self.assertEqual(r["counts"]["hidden"], 1)
        self.assertEqual(r["counts"]["fn_lexical_unflagged"], 2)
        self.assertAlmostEqual(r["rates"]["her"], 1/3)

    def test_recoveries_and_new_false_alarms_separate(self):
        r = score([unit("a","error","clear","flag",True),
                   unit("b","correct","clear","flag",True)])
        self.assertEqual(r["rates"]["herr_detection"], 1)
        self.assertEqual(r["rates"]["hidden_flag_precision"], .5)
        self.assertEqual(r["rates"]["introduced_fp_on_matched_correct"], 1)

    def test_abstention_does_not_erase_miss(self):
        r = score([unit("a","error","clear","defer",True)])
        self.assertEqual(r["rates"]["acoustic_coverage"], 0)
        self.assertEqual(r["rates"]["acoustic_missed_or_deferred"], 1)
        self.assertEqual(r["rates"]["herr_detection"], 0)

    def test_unresolved_separate(self):
        r = score([unit("u","unresolved","clear","flag",True)])
        self.assertIsNone(r["rates"]["her"])
        self.assertEqual(r["rates"]["reference_coverage"], 0)
        self.assertEqual(r["rates"]["acoustic_coverage"], 1)

    def test_zero_denominator(self):
        self.assertTrue(all(v is None for v in score([])["rates"].values()))

    def test_inconsistent_baseline_fails(self):
        with self.assertRaises(ValueError):
            score([unit("a","error","flag","flag",True)])

    def test_duplicate_key_fails(self):
        a = unit("a","error","clear","flag",True)
        with self.assertRaises(ValueError):
            score([a,a])

    def test_missing_lexical_match_is_not_hidden(self):
        r = score([unit("a","error","defer","flag",None)])
        self.assertIsNone(r["rates"]["herr_detection"])
        self.assertEqual(r["rates"]["her"], 0)

if __name__ == "__main__":
    unittest.main()
