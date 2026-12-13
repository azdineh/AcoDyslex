from itertools import product
from math import exp, log, prod
import unittest
from src.acoustic.ctc_score import ctc_log_probability, contrast, NEG_INF

def collapse(path):
    return tuple(x for i,x in enumerate(path) if x != "_" and (i==0 or x!=path[i-1]))

class TestCTC(unittest.TestCase):
    def test_matches_exhaustive_path_sum(self):
        raw=[{"_":.1,"a":.8,"b":.1},{"_":.3,"a":.1,"b":.6},{"_":.6,"a":.3,"b":.1}]
        frames=[{k:log(v) for k,v in f.items()} for f in raw]
        for seq in ((),("a",),("b",),("a","b"),("a","a")):
            exact=sum(prod(f[k] for f,k in zip(raw,p)) for p in product("_ab", repeat=3) if collapse(p)==seq)
            self.assertAlmostEqual(exp(ctc_log_probability(frames,seq,"_")),exact)

    def test_double_token_needs_blank(self):
        f={"_":log(.25),"a":log(.75)}
        self.assertEqual(ctc_log_probability([f,f],("a","a"),"_"),NEG_INF)

    def test_contrast_is_independent_of_words(self):
        f={"_":log(.1),"a":log(.2),"b":log(.7)}
        self.assertGreater(contrast([f],[("a",)],[("b",)],"_"),0)

    def test_invalid_frame_rejected(self):
        with self.assertRaises(ValueError):
            ctc_log_probability([{"a":0.0}],("a",),"_")
        with self.assertRaises(ValueError):
            ctc_log_probability([{"a":1.0,"_":0.0}],("a",),"_")

    def test_unscorable_contrast_is_none(self):
        self.assertIsNone(contrast([], [("a",)], [("b",)], "_"))
        f={"_":log(.1),"a":log(.2),"b":log(.7)}
        self.assertIsNone(contrast([f],[("a","a")],[("b",)],"_"))

    def test_no_reference_leakage_from_identical_paths(self):
        f={"_":log(.1),"a":log(.2),"b":log(.7)}
        with self.assertRaises(ValueError):
            contrast([f],[("a",)],[("a",)],"_")

if __name__ == "__main__":
    unittest.main()
