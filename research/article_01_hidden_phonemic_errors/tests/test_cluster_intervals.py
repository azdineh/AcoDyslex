import unittest
from src.evaluation.cluster_intervals import paired_interval


class ClusterIntervalTests(unittest.TestCase):
    def test_same_draw_applied_to_both_methods(self):
        r = paired_interval([(9, 9, 10), (0, 0, 3), (1, 1, 2)])
        self.assertEqual(r["interval"], [0., 0.])

    def test_unit_weighted_not_mean_of_speaker_rates(self):
        r = paired_interval([(0, 1, 1), (3, 0, 9)])
        self.assertEqual(r["difference"], -0.2)
        self.assertEqual(r["interval"], [-1/3, 1.0])
        self.assertEqual(r, paired_interval([(0, 1, 1), (3, 0, 9)]))

    def test_absent_and_single_source_support(self):
        self.assertIsNone(paired_interval([(0, 0, 0)])["difference"])
        r = paired_interval([(0, 0, 0), (0, 1, 1)])
        self.assertEqual(r["difference"], 1)
        self.assertIsNone(r["interval"])

    def test_zero_denominator_replicates_not_dropped(self):
        r = paired_interval([(0, 1, 1), (1, 0, 1)] + [(0, 0, 0)] * 10)
        self.assertGreater(r["undefined_draws"], 0)
        self.assertIsNone(r["interval"])

    def test_reject_invalid_counts(self):
        for row in [(0, 2, 1), (-1, 0, 1), (True, 0, 1), (0, 0)]:
            with self.assertRaises(ValueError):
                paired_interval([row])
