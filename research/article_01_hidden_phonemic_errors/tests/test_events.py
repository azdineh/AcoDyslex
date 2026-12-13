import unittest
from itertools import combinations, product

from src.evaluation.events import Event, score_events


class EventScoringTests(unittest.TestCase):
    def row(self, gold, pred):
        return score_events([("word", gold, pred)])

    def test_duplicate_predictions_cannot_recover_twice(self):
        event = Event("deletion", 0, 1)
        self.assertEqual(self.row([event], [event, event])["by_kind"]["deletion"],
                         dict(matched=1, missed=0, spurious=1, missed_deferred=0))

    def test_repetition_requires_correct_position(self):
        a, b = Event("deletion", 0, 1), Event("deletion", 2, 3)
        self.assertEqual(self.row([a], [b])["by_kind"]["deletion"],
                         dict(matched=0, missed=1, spurious=1, missed_deferred=0))

    def test_transposition_not_two_substitutions(self):
        t = Event("transposition", 1, 3)
        self.assertEqual(self.row([t], [t])["by_kind"]["transposition"]["matched"], 1)
        r = self.row([t], [Event("substitution", 1, 2), Event("substitution", 2, 3)])
        self.assertEqual(r["by_kind"]["transposition"]["missed"], 1)
        self.assertEqual(r["by_kind"]["substitution"]["spurious"], 2)

    def test_acceptable_variant_flag_is_spurious(self):
        self.assertEqual(self.row([], [Event("length", 0, 1)])["by_kind"]["length"]["spurious"], 1)

    def test_alignment_failure_is_deferred_not_clear(self):
        event = Event("insertion", 1, 1)
        self.assertEqual(self.row([event], None)["by_kind"]["insertion"]["missed_deferred"], 1)
        self.assertEqual(self.row([event], [])["by_kind"]["insertion"]["missed_deferred"], 0)
        self.assertEqual(self.row(None, [event])["by_kind"]["insertion"]["spurious"], 0)
        self.assertEqual(self.row(None, None)["units"],
                         dict(attempted=1, unresolved=1, deferred=1, scored=0))

    def test_reject_bad_span_and_duplicate_unit(self):
        with self.assertRaises(ValueError):
            Event("transposition", 0, 1)
        with self.assertRaises(ValueError):
            score_events([("word", [], []), ("word", [], [])])

    def test_exhaustive_small_sequences(self):
        a, b = Event("deletion", 0, 1), Event("deletion", 1, 2)
        cases = [s for i in range(4) for s in product((a, b), repeat=i)]
        for ref, hyp in product(cases, repeat=2):
            edges = [(i, j) for i, x in enumerate(ref) for j, y in enumerate(hyp) if x == y]
            best = max(n for n in range(min(len(ref), len(hyp)) + 1)
                       if any(len({i for i, _ in combo}) == len({j for _, j in combo}) == n
                              for combo in combinations(edges, n)))
            r = self.row(ref, hyp)["by_kind"]["deletion"]
            self.assertEqual((r["matched"], r["missed"], r["spurious"]),
                             (best, len(ref) - best, len(hyp) - best))
