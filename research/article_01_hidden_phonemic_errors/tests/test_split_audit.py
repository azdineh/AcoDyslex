import unittest
from src.evaluation.split_audit import check_split, require_paired_units


def fixture():
    return [dict(unit_id=f"u{i}", role=r, speaker=f"s{i}", recording=f"r{i}",
                 content=f"c{i}", prompt="same")
            for i, r in enumerate(("train", "validation", "test"))]


class SplitTests(unittest.TestCase):
    def test_prompt_overlap_distinguishes_evaluation_designs(self):
        self.assertTrue(check_split(fixture())["ok"])
        self.assertFalse(check_split(fixture(), disjoint_prompts=True)["ok"])
        self.assertEqual(check_split(fixture())["cross_split_group_counts"]["prompt"], 1)

    def test_speaker_rec_and_content_crossings_are_fatal_independently(self):
        for field in ("speaker", "recording", "content"):
            with self.subTest(field=field):
                rows = fixture()
                rows[2][field] = rows[0][field]
                result = check_split(rows)
                self.assertFalse(result["ok"])
                self.assertEqual(result["cross_split_group_counts"][field], 1)
                self.assertNotIn(rows[0][field], repr(result))

    def test_group_within_role_is_allowed(self):
        rows = fixture()
        rows.append(dict(rows[0], unit_id="other_word"))
        self.assertTrue(check_split(rows)["ok"])

    def test_missing_role_and_bad_or_duplicate_ids(self):
        self.assertFalse(check_split(fixture()[:2])["ok"])
        rows = fixture()
        with self.assertRaises(ValueError):
            check_split(rows + rows[:1])
        rows[1]["speaker"] = " "
        with self.assertRaises(ValueError):
            check_split(rows)

    def test_paired_units_do_not_require_same_order(self):
        result = require_paired_units(["a", "b"], {"lexical": ["a","b"], "acoustic": ["b","a"]})
        self.assertTrue(result["ok"])
        self.assertEqual(result["attempted"], 2)

    def test_omissions_extra_and_duplicates_are_not_hidden_by_equal_length(self):
        result = require_paired_units(["a", "b", "c"],
                                      {"lexical": ["a","b","c"], "acoustic": ["a","a","x"]})
        self.assertFalse(result["ok"])
        self.assertEqual(result["by_model"]["acoustic"], dict(missing=2, unexpected=1, duplicate=1))

    def test_inconsistent_recording_ownership_fails_even_within_role(self):
        rows = fixture()
        rows.append(dict(rows[0], unit_id="fourth", speaker="different"))
        result = check_split(rows)
        self.assertFalse(result["ok"])
        self.assertEqual(result["ambiguous_recording_owners"], 1)
        self.assertEqual(result["cross_split_group_counts"]["recording"], 0)
