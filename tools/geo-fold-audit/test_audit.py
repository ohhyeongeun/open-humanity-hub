# SPDX-License-Identifier: MIT OR Apache-2.0

import contextlib
import io
import json
import unittest
from math import isfinite, lcm
from pathlib import Path
from random import Random

import experiment
from geo_fold_audit import audit, main, mismatch

ROOT = Path(__file__).parent
S = (ROOT / "samples.csv").read_bytes()
T = (ROOT / "targets.csv").read_bytes()


class AuditTests(unittest.TestCase):
    def test_example(self):
        r = audit(S, T, ["interleaved", "grouped"], [10], True)
        self.assertEqual(r["splits"]["interleaved"]["w1_m"], 5)
        self.assertEqual(r["splits"]["grouped"]["distances_m"], [100, 90, 90, 100])
        self.assertEqual(r["splits"]["grouped"]["cv_farther_m"], 90)
        self.assertEqual(r["splits"]["interleaved"]["within"][1]["count"], 4)

    def test_collocation(self):
        s = b"x,y,f\n1,1,a\n1,1,b\n4,5,b"
        r = audit(s, T, ["f"], details=True)["splits"]["f"]
        self.assertEqual(r["distances_m"], [0, 0, 5])
        self.assertEqual(r["folds"]["b"]["within"][0]["fraction"], 0.5)

    def test_cdf_crossing(self):
        self.assertEqual(
            mismatch([0, 10], [5]),
            {"cv_nearer_m": 2.5, "cv_farther_m": 2.5, "w1_m": 5},
        )

    def test_quantile_oracle(self):
        rng = Random(7)
        for _ in range(250):
            a, b = [sorted(rng.choices(range(15), k=rng.randint(1, 12))) for _ in range(2)]
            n = lcm(len(a), len(b))
            expected = sum(abs(a[i * len(a) // n] - b[i * len(b) // n]) for i in range(n)) / n
            self.assertAlmostEqual(mismatch(a, b)["w1_m"], expected)

    def test_invalid(self):
        for body in [b"", b"1,2,a", b"nan,2,a\n3,4,b", b"0,0,\n1,1,b"]:
            with self.assertRaises(ValueError):
                audit(b"x,y,f\n" + body, T, ["f"])
        with self.assertRaises(ValueError):
            audit(S, T, ["grouped"], [-1])

    def test_bad_headers_csv_utf8_and_single_fold(self):
        # Missing requested fold column
        with self.assertRaises(ValueError):
            audit(b"x,y\n0,0\n1,1", T, ["missing"])
        # Repeated headers
        with self.assertRaises(ValueError):
            audit(b"x,y,f,f\n0,0,a,a\n1,1,b,b", T, ["f"])
        # Invalid UTF-8 bytes
        with self.assertRaises(ValueError):
            audit(b"\xff\xfe\x00", T, ["f"])
        # Extra trailing column on a row (None key in csv.DictReader)
        with self.assertRaises(ValueError):
            audit(b"x,y,f\n0,0,a,extra\n1,1,b", T, ["f"])
        # Single fold only
        with self.assertRaises(ValueError):
            audit(b"x,y,f\n0,0,only\n1,1,only", T, ["f"])
        # Invalid fold column specifications
        for bad_cols in ([], ["x"], ["f", "f"]):
            with self.assertRaises(ValueError):
                audit(b"x,y,f\n0,0,a\n1,1,b", T, bad_cols)

    def test_invariance(self):
        shifted = b"x,y,g\n5,110,B\n5,100,B\n5,10,A\n5,0,A"
        a = audit(shifted, b"x,y\n5,5\n5,105", ["g"])
        self.assertEqual(a["splits"]["g"], audit(S, T, ["grouped"])["splits"]["grouped"])

    def test_cli_main_outputs_json_and_handles_errors(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            main(
                [
                    str(ROOT / "samples.csv"),
                    str(ROOT / "targets.csv"),
                    "--folds",
                    "interleaved",
                    "grouped",
                    "--radii",
                    "10",
                    "--details",
                ]
            )
        parsed = json.loads(stdout.getvalue())
        self.assertEqual(parsed, audit(S, T, ["interleaved", "grouped"], [10.0], True))

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as ctx:
            main([str(ROOT / "nonexistent.csv"), str(ROOT / "targets.csv")])
        self.assertEqual(ctx.exception.code, 2)

    def test_experiment_smoke(self):
        rows = list(experiment.run(0))
        self.assertEqual(
            [key for key, _ in rows],
            [("local", "random"), ("local", "site"), ("north", "random"), ("north", "site")],
        )
        for _, metrics in rows:
            self.assertEqual(len(metrics), 4)
            self.assertTrue(all(isfinite(v) and v >= 0 for v in metrics))
