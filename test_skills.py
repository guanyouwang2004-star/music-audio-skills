"""Run with python3 -B -m unittest -v from the repository root."""
import random
import runpy
import struct
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "skills"


def load(name):
    return runpy.run_path(str(next(ROOT.glob("*/scripts/" + name + ".py"))))[name if name == "gaps" else {"abx":"trial", "pulse":"analyze", "paired":"compare"}[name]]


class Checks(unittest.TestCase):
    def test_pulse(self):
        analyze = load("pulse")
        rng = random.Random(42)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.wav"
            for period in (0.3, 0.5, 0.75, 1.0):
                for channels in (1, 2):
                    for amplitude in (0, rng.randint(100, 30000)):
                        with wave.open(str(path), "wb") as f:
                            f.setparams((channels, 2, 8000, 0, "NONE", ""))
                            frame = struct.pack("<h", amplitude) * channels
                            f.writeframes(((frame * 80) + bytes((int(8000*period)-80)*2*channels))*6)
                        self.assertEqual(analyze(path)["pulse_bpm"], 60 / period if amplitude else None)

    def test_abx(self):
        trial = load("abx")
        for n in range(1, 41):
            key = trial(42, n)["operator_only"]
            self.assertEqual(trial(42, n, key)["p_one_sided"], 2**-n)
            self.assertEqual(trial(42, n, key.translate(str.maketrans("AB","BA")))["hits"], 0)
            with self.assertRaises(ValueError):
                trial(42, n, key[:-1])

    def test_pairs(self):
        compare = load("paired")
        rows = [dict(track=str(i), baseline=i, candidate=i+2) for i in range(10)]
        self.assertEqual(compare(rows, "lower")["bootstrap95"], [-2, -2])
        self.assertEqual(compare(rows, "higher")["mean_improvement"], 2)
        self.assertIsNone(compare(rows[:1], "higher")["bootstrap95"])
        with self.assertRaises(ValueError):
            compare(rows*2, "higher")
        for i, row in enumerate(rows):
            row["candidate"] = i*i
        self.assertEqual(compare(rows, "higher"), compare(rows[::-1], "higher"))

    def test_gaps(self):
        gaps = load("gaps")
        for level in ("gate", "required", "preferred"):
            for evidence in ("", " ", "demo"):
                row = dict(requirement="DSP", priority=level, evidence=evidence)
                self.assertEqual(gaps([row])[level], [] if evidence.strip() else ["DSP"])
        with self.assertRaises(ValueError):
            gaps([dict(requirement="DSP", priority="unknown", evidence="")])
