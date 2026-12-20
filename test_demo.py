import random
import unittest
from examples import demo


class DemoTests(unittest.TestCase):
    def test_filter_invariants(self):
        rng = random.Random(2026)
        for _ in range(60):
            hz = rng.uniform(5, 7900)
            x = [rng.uniform(-1, 1) for _ in range(rng.randint(2, 512))]
            y = list(demo.lowpass(x, hz))
            self.assertEqual(len(x), len(y))
            self.assertLessEqual(max(map(abs, y)), max(map(abs, x)))
            self.assertEqual(list(demo.lowpass([-v for v in x], hz)), [-v for v in y])
            self.assertEqual(list(demo.lowpass([0]*len(x), hz)), [0]*len(x))

    def test_audio_and_helpers(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            a, b = demo.render(path)
            self.assertEqual(len(a), 4 * demo.SR)
            self.assertNotEqual(a, b)
            self.assertLess(abs(demo.rms(a)/demo.rms(b)-1), .001)
            for name in ("before", "after"):
                result = demo.example("pulse", path/(name+".wav"))
                self.assertEqual(result["pulse_bpm"], 120)
                self.assertEqual(len(result["onsets_s"]), 8)
            self.assertEqual(demo.example("paired", demo.ROOT/"examples/scores.csv", "higher")["mean_improvement"], 1)
            self.assertEqual(demo.example("gaps", demo.ROOT/"examples/matrix.csv")["required"], ["C++"])
            self.assertEqual(demo.example("abx", "42", "4", "ABBA")["n"], 4)
